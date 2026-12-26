API_KEY = "YOUR_OPENAI_API_KEY"
import requests
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.utils import platform

if platform == 'android':
    from jnius import autoclass
    from plyer import tts
    PythonActivity = autoclass('org.kivy.android.PythonActivity')
    Intent = autoclass('android.content.Intent')
    Uri = autoclass('android.net.Uri')

class JarvisApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        self.status_label = Label(text="[b]J.A.R.V.I.S // ONLINE[/b]\nWaiting for command...", markup=True, color=(0, 0.95, 1, 1), font_size='20sp', halign='center')
        self.layout.add_widget(self.status_label)
        self.cmd_input = TextInput(hint_text="Type command...", multiline=False, size_hint=(1, 0.2), font_size='18sp')
        self.layout.add_widget(self.cmd_input)
        self.send_btn = Button(text="EXECUTE COMMAND", size_hint=(1, 0.2), background_color=(0, 0.8, 1, 1), font_size='18sp')
        self.send_btn.bind(on_press=self.process_command)
        self.layout.add_widget(self.send_btn)
        return self.layout

    def speak(self, text):
        self.status_label.text = f"[b]JARVIS:[/b]\n{text}"
        if platform == 'android':
            try:
                tts.speak(text)
            except Exception as e:
                print(e)

    def open_url_android(self, url):
        if platform == 'android':
            intent = Intent(Intent.ACTION_VIEW, Uri.parse(url))
            PythonActivity.mActivity.startActivity(intent)

    def process_command(self, instance):
        user_text = self.cmd_input.text.strip()
        if not user_text:
            return
        self.cmd_input.text = ""
        self.status_label.text = "Processing..."
        if "claude" in user_text.lower() and "open" in user_text.lower():
            self.speak("Opening Claude AI now, Sir.")
            self.open_url_android("https://claude.ai")
            return
        elif "youtube" in user_text.lower() and "open" in user_text.lower():
            self.speak("Opening YouTube, Sir.")
            self.open_url_android("https://youtube.com")
            return
        try:
            headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
            data = {"model": "gpt-4o-mini", "messages": [{"role": "system", "content": "You are JARVIS. Reply concisely in 2 sentences."}, {"role": "user", "content": user_text}]}
            res = requests.post("https://openai.com", headers=headers, json=data)
            self.speak(res.json()["choices"][0]["message"]["content"])
        except Exception as e:
            self.speak(f"Error: {e}")

if __name__ == '__main__':
    JarvisApp().run()
