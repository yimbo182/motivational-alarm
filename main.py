import webbrowser
from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.properties import StringProperty, ListProperty
from kivy.core.window import Window
from datetime import datetime

# Configurar tamaño de ventana para pruebas (opcional, imita un teléfono)
# Window.size = (360, 640)  # Comentado para que se adapte a la pantalla del dispositivo en Android

class AlarmScreen(Screen):
    status_text = StringProperty("Sin alarmas activas")
    alarms = ListProperty([])  # Lista de diccionarios: {'time': (h, m), 'url': url, 'active': True}
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.alarm_event = None
        # Verificar cada segundo
        self.alarm_event = Clock.schedule_interval(self.check_alarm, 1)

    def add_alarm(self):
        hour = self.ids.hour_input.text
        minute = self.ids.minute_input.text
        url = self.ids.url_input.text
        
        if not hour.isdigit() or not minute.isdigit():
            self.status_text = "Formato de hora inválido"
            return

        h = int(hour)
        m = int(minute)
        
        if not (0 <= h < 24 and 0 <= m < 60):
            self.status_text = "Rango de hora inválido"
            return

        if not url:
            url = "https://www.youtube.com/watch?v=ZXsQAXx_ao0" # URL por defecto

        # Añadir a la lista de alarmas
        new_alarm = {'time': (h, m), 'url': url, 'active': True}
        self.alarms.append(new_alarm)
        
        # Actualizar la vista (esto se manejará en el KV con RecycleView o similar, 
        # pero por ahora actualizamos el texto de estado para confirmar)
        self.status_text = f"Alarma añadida para {h:02d}:{m:02d}"
        
        # Limpiar inputs
        self.ids.hour_input.text = ""
        self.ids.minute_input.text = ""
        self.ids.url_input.text = ""

    def check_alarm(self, dt):
        now = datetime.now()
        current_h = now.hour
        current_m = now.minute
        current_s = now.second

        # Solo verificar al inicio del minuto (segundo 0) para evitar múltiples disparos
        # O usar una bandera. Aquí usaremos una lógica simple: si coincide y está activa.
        
        for alarm in self.alarms:
            if alarm['active']:
                h, m = alarm['time']
                if current_h == h and current_m == m and current_s == 0:
                    self.trigger_alarm(alarm)

    def trigger_alarm(self, alarm):
        self.status_text = f"¡DESPIERTA! Abriendo: {alarm['url']}"
        
        # Desactivar la alarma para que no suene de nuevo inmediatamente (o mañana)
        # Si queremos que sea diaria, tendríamos que manejar lógica de fechas.
        # Por ahora, la desactivamos para este minuto.
        # En una app real, usaríamos un booleano 'triggered_today'.
        
        # Abrir navegador
        try:
            webbrowser.open(alarm['url'])
        except Exception as e:
            self.status_text = f"Error al abrir navegador: {e}"

    def stop_alarm(self):
        # En esta lógica simple, detener alarma podría significar limpiar el estado
        self.status_text = "Alarma detenida"

    def remove_alarm(self, alarm_index):
        if 0 <= alarm_index < len(self.alarms):
            del self.alarms[alarm_index]
            self.status_text = "Alarma eliminada"

class AlarmApp(App):
    def build(self):
        Window.softinput_mode = 'below_target'
        sm = ScreenManager()
        sm.add_widget(AlarmScreen(name='main'))
        return sm

if __name__ == '__main__':
    AlarmApp().run()
