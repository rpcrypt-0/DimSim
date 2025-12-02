import tkinter as tk
import keyboard
import ctypes
from ctypes import windll
class DimmerOverlay:
    def __init__(self):
        self.root = tk.Tk()
        self.is_visible = False
        self.target_opacity = 0.1  
        self.current_opacity = 0.0 
        self.root.title("Dimmer")
        self.root.configure(bg="black")
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.0) 
        w = self.root.winfo_screenwidth()
        h = self.root.winfo_screenheight()
        self.root.geometry(f"{w}x{h}+0+0")
        self.root.after(100, self.set_click_through)
        keyboard.add_hotkey('ctrl+F2', self.toggle_visible)
        keyboard.add_hotkey('page up', self.brightness_up)
        keyboard.add_hotkey('page down', self.brightness_down)
        keyboard.add_hotkey('shift+f2', self.close_app)
        print("Dimmer Running...")
        print("Ctrl+F2: On/Off | PgUp: Brighter | PgDn: Darker | Shift+F2: Exit")
        self.check_state_loop()
        self.root.mainloop()

    def set_click_through(self):
        try:
            hwnd = windll.user32.GetParent(self.root.winfo_id())           
            old_style = windll.user32.GetWindowLongW(hwnd, -20)            
            new_style = old_style | 0x00080000 | 0x00000020
            windll.user32.SetWindowLongW(hwnd, -20, new_style)
        except Exception as e:
            print(f"Click-through error: {e}")

    def check_state_loop(self):
        if self.is_visible: 
            if self.current_opacity != self.target_opacity:
                self.root.attributes("-alpha", self.target_opacity)
                self.current_opacity = self.target_opacity
                self.root.lift()
                self.root.attributes("-topmost", True)
        else:
            if self.current_opacity != 0.0:
                self.root.attributes("-alpha", 0.0)
                self.current_opacity = 0.0
        self.root.after(50, self.check_state_loop)

    def toggle_visible(self):
        self.is_visible = not self.is_visible
        if self.is_visible:
            print("Dimmer: ON")
            
            self.set_click_through()
        else:
            print("Dimmer: OFF")

    def brightness_up(self):
        
        if self.is_visible and self.target_opacity > 0.05:
            self.target_opacity = round(self.target_opacity - 0.05, 2)
            print(f"Opacity: {int(self.target_opacity*100)}%")

    def brightness_down(self):
        
        if self.is_visible and self.target_opacity < 0.9:
            self.target_opacity = round(self.target_opacity + 0.05, 2)
            print(f"Opacity: {int(self.target_opacity*100)}%")

    def close_app(self):
        self.root.destroy()
        exit()

if __name__ == "__main__":
    DimmerOverlay()