from android import activity
from jnius import autoclass
from kivy.app import App
from kivy.clock import Clock
from kivy.uix.button import Button

Intent = autoclass("android.content.Intent")
Speech = autoclass("android.speech.RecognizerIntent")
me = autoclass("org.kivy.android.PythonActivity").mActivity


class Rushi(App):
    def build(self):
        activity.bind(on_activity_result=self.result)
        self.button = Button(text="BOLO", font_size=60)
        self.button.bind(on_press=self.listen)
        return self.button

    def listen(self, _):
        intent = Intent(Speech.ACTION_RECOGNIZE_SPEECH)
        intent.putExtra(Speech.EXTRA_LANGUAGE_MODEL, Speech.LANGUAGE_MODEL_FREE_FORM)
        intent.putExtra(Speech.EXTRA_LANGUAGE, "en-IN")
        me.startActivityForResult(intent, 1)

    def result(self, request, code, data):
        if request != 1 or data is None:
            return
        found = data.getStringArrayListExtra(Speech.EXTRA_RESULTS)
        text = str(found.get(0)).lower()
        Clock.schedule_once(lambda dt: self.open_app(text))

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
                me.startActivity(pm.getLaunchIntentForPackage(package))
                return
        self.button.text = "Nahi mili: " + text


Rushi().run()
