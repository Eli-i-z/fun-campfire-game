import tkinter as tk
from multiprocessing import Process
import time

# Create a separate function for the punishment window logic.
# This will be run by a separate process.
def punishment_window_process():
    """Spawns a window that ignores the close button in its own process."""
    win = tk.Tk()
    win.geometry("300x150")
    win.title("🔥")
    # Keep the window on top of others
    win.attributes("-topmost", True)  
    # Override the close button to do nothing
    win.protocol("WM_DELETE_WINDOW", lambda: None)

    label_text = "Keep the fire going next time...."
    label = tk.Label(win, text=label_text, font=("Helvetica", 12))
    label.pack(pady=20)
    
    # This mainloop is for this specific window only
    win.mainloop()

def main():
    root = tk.Tk()
    root.title("Keep Fire Alive Or Else Pc Go ByeBye")

    wood = tk.IntVar(value=0)
    fire = tk.IntVar(value=5)
    fireTicks = tk.IntVar(value=5)

    def punish_with_windows_advanced():
        """Spawns multiple unclosable windows in separate processes."""
        print("Spawning punishment windows...")
        for _ in range(50):
            # Create a new process for each window
            p = Process(target=punishment_window_process)
            p.start()
            time.sleep(0.5)

    def fire_logic():
        if fire.get() <= 0:
            punish_with_windows_advanced()
            # After starting punishment, stop the main app loop.
            root.destroy()
            return
        
        # Decrease fire ticks and fire
        if fireTicks.get() == 0:
            fireTicks.set(5)
            fire.set(fire.get() - 1)
        else:
            fireTicks.set(fireTicks.get() - 1)
    
        # Schedule the next update
        root.after(1000, fire_logic)

    def stoke_fire():
        if wood.get() > 0:
            wood.set(wood.get() - 1)
            fire.set(fire.get() + 1)

    def increment_wood():
        wood.set(wood.get() + 1)

    # UI setup
    wood_label = tk.Label(root, text="Wood", font=("Arial", 24))
    wood_label.grid(row=0, column=0)

    wood_num = tk.Label(root, textvariable=wood, font=("Arial", 24))
    wood_num.grid(row=1, column=0)

    wood_button = tk.Button(root, text="Chop Wood", command=increment_wood, font=("Arial", 16))
    wood_button.grid(row=2, column=0)

    fire_label = tk.Label(root, text="Fire", font=("Arial", 24))
    fire_label.grid(row=0, column=1)

    fire_num = tk.Label(root, textvariable=fire, font=("Arial", 24))
    fire_num.grid(row=1, column=1)

    fire_button = tk.Button(root, text="Stoke Fire", command=stoke_fire, font=("Arial", 16))
    fire_button.grid(row=2, column=1)

    # Start the game logic loop
    fire_logic()

    root.mainloop()

if __name__ == "__main__":
    main()
