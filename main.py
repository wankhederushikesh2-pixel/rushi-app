
from android import activity
from jnius import autoclass
from kivy.app import App
from kivy.clock import Clock
from kivy.uix.label import Label

Intent = autoclass("android.content.Intent")
Speech = autoclass("android.speech.RecognizerIntent")
me = autoclass("org.kivy.android.PythonActivity").mActivity


class Rushi(App):

    def build(self):
        activity.bind(on_activity_result=self.result)

        self.status = Label(
            text="RUSHI READY\nListening...",
            font_size=30
        )

        Clock.schedule_once(self.listen, 1)
        return self.status

    def listen(self, dt=0):
        self.status.text = "Listening..."
        intent = Intent(Speech.ACTION_RECOGNIZE_SPEECH)
        intent.putExtra(
            Speech.EXTRA_LANGUAGE_MODEL,
            Speech.LANGUAGE_MODEL_FREE_FORM
        )
        intent.putExtra(Speech.EXTRA_LANGUAGE, "en-IN")

        me.startActivityForResult(intent, 1)

    def result(self, request, code, data):
        if request != 1:
            return

        if data is None:
            self.status.text = "Ready. Tap to retry by reopening listening."
            return

        found = data.getStringArrayListExtra(
            Speech.EXTRA_RESULTS
        )

        if found is None or found.size() == 0:
            self.status.text = "No voice detected"
            return

        text = str(found.get(0)).lower()
        self.status.text = "You said: " + text

        Clock.schedule_once(
            lambda dt: self.open_app(text), 0.5
        )

    def open_app(self, text):
        for word in ("hello", "rushi", "open", "kholo", " "):
            text = text.replace(word, "")

        pm = me.getPackageManager()
        intent = Intent(Intent.ACTION_MAIN)
        intent.addCategory(Intent.CATEGORY_LAUNCHER)

        apps = pm.queryIntentActivities(intent, 0)

        for i in range(apps.size()):
            info = apps.get(i)
            name = str(info.loadLabel(pm)).lower().replace(" ", "")

            if text and text in name:
                package = info.activityInfo.packageName
                launch = pm.getLaunchIntentForPackage(package)

                if launch is not None:
                    me.startActivity(launch)
                    return

        self.status.text = "App nahi mili: " + text


Rushi().run()
