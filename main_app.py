from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.clock import Clock
from kivy.properties import BooleanProperty
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
import instructions
import ruffier

name = ''
age = ''
p1 = 0
p2 = 0
p3 = 0
WHITE = get_color_from_hex('#E7ECEF')
RED = get_color_from_hex('#69140E')
BLACK = get_color_from_hex('##252024')


class Seconds(Label):
    done = BooleanProperty(False)  # Свойство для отслеживания завершения
    def __init__(self, total, **kwargs):
        self.total = total
        self.current = 0
        super().__init__(text="Прошло секунд: 0", color=BLACK)
   
    def start(self):
        Clock.schedule_interval(self.change, 1)

    def change(self, dt):
        self.current += 1
        self.text = "Прошло секунд: " + str(self.current)
        if self.current >= self.total:
            self.done = True  # Устанавливаем флаг завершения
            return False

    def restart(self, total, **kwargs):
        self.done = False
        self.total = total
        self.current = 0
        self.text= 'Прошло секунд: ' + str(self.current)
        self.start()

def check_int(age):
    try:
        return int(age)
    except:
        return False

class InstrScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs) 
        vl = BoxLayout(orientation='vertical', spacing=3)
        self.btn_start = Button(text='Начать', size_hint=(.3, .2), pos_hint={'center_x':0.5}, background_color = RED, background_normal='')
        self.btn_start.on_press = self.next
        hl1 = BoxLayout(size_hint=(.75, None), height='30sp')
        hl2 = BoxLayout(size_hint=(.75, None), height='30sp')
        self.name_input = TextInput(multiline=False, background_normal='')
        self.ages_input = TextInput(multiline=False, background_normal='')
        vl.add_widget(Label(text=instructions.txt_instruction, color=BLACK))
        hl1.add_widget(Label(text='Введите имя:', color=BLACK))
        hl1.add_widget(self.name_input)
        hl2.add_widget(Label(text='Введите возраст:', color=BLACK))
        hl2.add_widget(self.ages_input)
        vl.add_widget(hl1)
        vl.add_widget(hl2)
        vl.add_widget(self.btn_start)
        Window.clearcolor = WHITE
        self.add_widget(vl)

    def next(self):
        global name, age
        name = self.name_input.text
        age = check_int(self.ages_input.text)
        if age == False or age<7:
            age = 7
            self.ages_input.text = str(age)
        else:
            self.manager.current = 'SecScr'

class SecScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs) 
        self.next_scr = False
        self.lbl_sec = Seconds(1) 
        self.lbl_sec.bind(done=self.timer_finished)
        vl = BoxLayout(orientation='vertical', spacing=3)
        self.btn_continue = Button(text='Начать', size_hint=(.3, .2), pos_hint={'center_x':0.5}, background_color = RED, background_normal='')
        self.btn_continue.on_press = self.next
        hl = BoxLayout(size_hint=(.75, None), height='30sp')
        self.measurment = TextInput(multiline=False, background_normal='')
        self.measurment.set_disabled(True)
        vl.add_widget(Label(text=instructions.txt_test1, color=BLACK))
        vl.add_widget(self.lbl_sec)
        hl.add_widget(Label(text='Введите результат', color=BLACK))
        hl.add_widget(self.measurment)
        vl.add_widget(hl)
        vl.add_widget(self.btn_continue)
        self.add_widget(vl)
        Window.clearcolor = WHITE
        self.next_scr = False

    def next(self):

        if not self.next_scr:
            self.btn_continue.set_disabled(True)
            self.measurment.set_disabled(True)
            self.lbl_sec.start()

        else:
            global p1
            p1 = check_int(self.measurment.text)
            if p1 == False or p1<=0:
                p1=0
                self.measurment.text = str(p1)
            else:
                self.manager.current = 'ThirdScr'

    def timer_finished(self, *args):
        self.next_scr = True
        self.btn_continue.set_disabled(False)
        self.measurment.set_disabled(False)
        self.btn_continue.text = 'Продолжить'


class ThirdScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs) 
        vl = BoxLayout(orientation='vertical')
        self.btn_continue = Button(text='Продолжить', size_hint=(.3, .2), pos_hint={'center_x':0.5}, background_color = RED, background_normal='')
        self.btn_continue.on_press = self.next
        vl.add_widget(Label(text=instructions.txt_sits, color=BLACK))
        vl.add_widget(self.btn_continue)
        Window.clearcolor = WHITE
        self.add_widget(vl)

    def next(self):
        self.manager.current = 'FourthScr'

class FourthScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs) 
        self.next_scr = False
        self.lbl_sec = Seconds(15)
        self.lbl_sec.bind(done=self.timer_finished)
        vl = BoxLayout(orientation='vertical', spacing=3)
        self.btn_end = Button(text='Начать', size_hint=(.3, .2), pos_hint={'center_x':0.5}, background_color = RED, background_normal='')
        self.btn_end.on_press = self.next
        hl1 = BoxLayout(size_hint=(.75, None), height='30sp')
        hl2 = BoxLayout(size_hint=(.75, None), height='30sp')
        self.result1 = TextInput(multiline=False, background_normal='')
        self.result2 = TextInput(multiline=False, background_normal='')
        self.result1.set_disabled(True)
        self.result2.set_disabled(True)
        vl.add_widget(Label(text=instructions.txt_test3, color=BLACK))
        vl.add_widget(self.lbl_sec)
        hl1.add_widget(Label(text='Результат:', color=BLACK))
        hl1.add_widget(self.result1)
        hl2.add_widget(Label(text='Результат после отдыха:', color=BLACK))
        hl2.add_widget(self.result2)
        vl.add_widget(hl1)
        vl.add_widget(hl2)
        vl.add_widget(self.btn_end)
        Window.clearcolor = WHITE
        self.add_widget(vl)
        self.stage = 0

    def timer_finished(self, *args):
        self.btn_end.set_disabled(True)
        if self.lbl_sec.done:
            if self.stage == 0:
                self.stage = 1
                self.lbl_sec.restart(30)
                self.result1.set_disabled(False)

            elif self.stage == 1:
                self.stage = 2
                self.lbl_sec.restart(15)

            elif self.stage == 2:
                self.result2.set_disabled(False)
                self.btn_end.set_disabled(False)
                self.btn_end.text = 'Продолжить'
                self.next_scr = True

    def next(self):

        if not self.next_scr:
            self.btn_end.set_disabled(True)
            self.result1.set_disabled(True)
            self.result2.set_disabled(True)
            self.lbl_sec.start()

        else:
            global p2, p3
            p2 = check_int(self.result1.text)
            p3 = check_int(self.result2.text)
            if p2 == False or p2<=0:
                p2=0
                self.result1.text = str(p2)

            elif p3 == False or p3<0:
                p3=0
                self.result2.text = str(p3)

            else:
                self.manager.current = 'EndScr'

class EndScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs) 
        vl = BoxLayout(orientation='vertical', spacing=8, padding=8)
        self.lbl = Label(text='', color=BLACK)
        vl.add_widget(self.lbl)
        Window.clearcolor = WHITE
        self.add_widget(vl)
        self.on_enter = self.get_result

    def get_result(self):
        self.lbl.text = ruffier.test(p1,p2,p3,age)

class MyApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(InstrScr(name='Start_scr'))
        sm.add_widget(SecScr(name='SecScr'))
        sm.add_widget(ThirdScr(name='ThirdScr'))
        sm.add_widget(FourthScr(name='FourthScr'))
        sm.add_widget(EndScr(name='EndScr'))
        return sm

MyApp().run()