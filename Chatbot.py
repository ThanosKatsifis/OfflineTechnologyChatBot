from sentence_transformers import SentenceTransformer, util
import tkinter as tk
from tkinter import scrolledtext

model = SentenceTransformer('all-MiniLM-L6-v2')

qa_pairs = [
    ("laptop fan always running", "High background usage or dust buildup can cause constant fan noise."),
    ("phone screen too dim", "Disable auto‑brightness and increase brightness manually."),
    ("windows taskbar frozen", "Restart Windows Explorer from Task Manager to unfreeze the taskbar."),
    ("macbook trackpad gestures not working", "Enable gestures in System Preferences under Trackpad."),
    ("android wifi slow only on phone", "Reset network settings to restore proper WiFi performance."),
    ("iphone bluetooth disconnecting", "Reset network settings and re‑pair your Bluetooth device."),
    ("pc usb device keeps disconnecting", "Try a different USB port and disable USB power saving."),
    ("monitor colors look washed out", "Set the correct color profile and disable HDR if not needed."),
    ("gpu usage low in games", "Enable high‑performance mode in Windows and GPU control panel."),
    ("cpu bottleneck gaming", "Lower CPU‑heavy settings like shadows and draw distance."),
    ("phone apps not updating", "Clear Play Store/App Store cache and retry updates."),
    ("windows notifications not showing", "Enable notifications in Settings > System > Notifications."),
    ("macbook keyboard keys sticking", "Clean the keyboard with compressed air to remove debris."),
    ("android phone restarting randomly", "Check for overheating or uninstall recently added apps."),
    ("iphone battery percentage stuck", "Restart the device to refresh battery reporting."),
    ("pc ethernet not working", "Disable and re‑enable the network adapter in Device Manager."),
    ("wifi no internet but connected", "Flush DNS using 'ipconfig /flushdns' to fix connectivity."),
    ("windows search not working", "Restart the Windows Search service to restore functionality."),
    ("mac spotlight search slow", "Rebuild the Spotlight index to improve search speed."),
    ("android camera not focusing", "Clean the lens and reset camera settings."),
    ("iphone apps stuck on loading", "Sign out and back into your Apple ID to refresh downloads."),
    ("pc time keeps changing", "Sync your clock with an internet time server."),
    ("monitor flickering only in games", "Update GPU drivers and check refresh rate settings."),
    ("gpu fans loud under load", "Increase fan curve gradually or improve case airflow."),
    ("cpu undervolt safe", "Undervolting is safe if done gradually and tested for stability."),
    ("phone hotspot slow", "Switch hotspot band to 5GHz for faster speeds."),
    ("windows bluetooth missing", "Reinstall Bluetooth drivers and enable the service."),
    ("macbook audio crackling", "Reset the NVRAM/PRAM to fix audio issues."),
    ("android battery draining overnight", "Disable background sync for apps you don’t use."),
    ("iphone storage recommendations", "Enable 'Offload Unused Apps' to save space."),
    ("pc apps opening on wrong monitor", "Set your main display in Windows Display Settings."),
    ("monitor ghosting", "Enable overdrive/response time settings on your monitor."),
    ("gpu artifacting", "Artifacts usually indicate overheating or failing VRAM."),
    ("cpu thermal throttling", "Improve cooling or reduce voltage to prevent throttling."),
    ("phone vibration not working", "Check vibration settings and test in safe mode."),
    ("windows keyboard layout wrong", "Switch layout using Win + Space."),
    ("macbook slow after update", "Reset SMC and close heavy background apps."),
    ("android notifications delayed", "Disable battery optimization for messaging apps."),
    ("iphone wifi greyed out", "A full network reset usually restores WiFi functionality."),
    ("pc screen tearing", "Enable V‑Sync or G‑Sync/FreeSync depending on your monitor."),
    ("gpu driver rollback", "Rolling back drivers can fix issues after a bad update."),
    ("cpu fan not spinning", "Check BIOS fan settings and ensure the fan header is connected."),
    ("phone gps inaccurate", "Calibrate GPS by enabling high‑accuracy mode."),
    ("windows black screen after login", "Disable Fast Startup to fix post‑login black screens."),
    ("macbook external monitor not detected", "Use a different cable or reset SMC."),
    ("android sd card corrupted", "Backup data and reformat the SD card."),
    ("iphone camera black screen", "Force close the camera app and restart the phone."),
    ("pc apps crashing on startup", "Reinstall Visual C++ redistributables."),
    ("monitor input lag", "Enable Game Mode and disable post‑processing features."),
    ("gpu power limit throttling", "Increase power limit in GPU control panel if supported."),
    ("cpu overclock unstable", "Reduce clock speed or increase voltage slightly."),
    ("phone charging port loose", "Clean the port carefully with a wooden toothpick."),
    ("windows wifi adapter missing", "Enable the adapter in BIOS or reinstall drivers."),
    ("macbook battery draining fast", "Check Activity Monitor for apps using high energy."),
    ("android phone stuck in safe mode", "Restart and ensure volume buttons aren’t stuck."),
    ("iphone screen yellow tint", "Disable True Tone and Night Shift."),
    ("pc random beeping", "Beep codes indicate hardware issues like RAM or GPU."),
    ("monitor no audio", "Select the monitor as the audio output device."),
    ("gpu not reaching full usage", "Disable V‑Sync and ensure the game uses the correct GPU."),
    ("cpu fan curve setup", "Use BIOS or software to create a custom fan curve."),
    ("phone mobile data not working", "Reset APN settings to restore mobile data."),
    ("windows apps blurry", "Enable 'Fix scaling for apps' in display settings."),
    ("macbook fans loud", "Check Activity Monitor for runaway processes."),
    ("android bluetooth audio stutter", "Disable battery optimization for Bluetooth apps."),
    ("iphone touch id not working", "Re‑register your fingerprints for better accuracy."),
    ("pc bios time wrong", "Replace the CMOS battery if time keeps resetting."),
    ("monitor oversaturated colors", "Disable dynamic contrast and adjust color temperature."),
    ("gpu low power mode", "Ensure the GPU is set to maximum performance in settings."),
    ("cpu usage spikes", "Background updates or antivirus scans can cause spikes."),
    ("phone screen rotation not working", "Enable auto‑rotate in quick settings."),
    ("windows file history not backing up", "Reconnect the backup drive and restart the service."),
    ("macbook keyboard shortcuts not working", "Reset keyboard settings to default."),
    ("android phone microphone quiet", "Disable noise suppression in call settings."),
    ("iphone speaker crackling", "Restart the device and test with different audio apps."),
    ("pc ethernet slow", "Disable power saving on the network adapter."),
    ("monitor black bars", "Set the correct aspect ratio in display settings."),
    ("gpu driver clean install", "Use DDU to remove old drivers before reinstalling."),
    ("cpu cooler not mounted properly", "Re‑seat the cooler to improve temperatures."),
    ("phone camera grainy", "Increase lighting and clean the lens."),
    ("windows apps not opening", "Run System File Checker to repair corrupted files."),
    ("macbook slow wifi", "Reset PRAM and renew DHCP lease."),
    ("android phone stuck on logo", "Boot into recovery and wipe cache partition."),
    ("iphone apps crashing", "Update iOS and reinstall the affected apps."),
    ("pc fans not spinning", "Check fan headers and PSU cables."),
    ("monitor dimming automatically", "Disable adaptive brightness."),
    ("gpu memory full", "Lower texture quality in games to reduce VRAM usage."),
    ("cpu idle temp high", "Check for dust buildup or background processes."),
    ("phone notifications silent", "Check Do Not Disturb mode."),
    ("windows bluetooth audio low quality", "Disable Hands‑Free Telephony in device settings."),
    ("macbook external keyboard not working", "Reset SMC and reconnect the keyboard."),
    ("android phone lagging", "Clear system cache and uninstall heavy apps."),
    ("iphone lagging after update", "Reset settings without erasing data."),
    ("pc random usb disconnects", "Disable USB selective suspend."),
    ("monitor not waking from sleep", "Disable deep sleep mode in monitor settings."),
    ("gpu stuttering", "Enable hardware‑accelerated GPU scheduling."),
    ("cpu fan loud on startup", "Fans spin fast during POST — this is normal."),
    ("slow laptop lag freezing",
     "Try disabling startup apps and checking Task Manager for heavy processes."),
    ("wifi internet connection drop weak signal",
     "Restart your router and switch to the 5GHz band if available."),

    ("battery drain phone overheating",
     "Close background apps, lower screen brightness, and disable Bluetooth/GPS when not needed."),

    ("best programming language learn coding",
     "Python is the best starting point — simple, powerful, and widely used."),

    ("windows error crash blue screen",
     "Update your drivers and check for corrupted system files using 'sfc /scannow'."),

    ("android iphone choose which better",
     "Both are good — Android offers customization, iPhone offers stability and long updates."),

    ("pc build parts gpu cpu ram",
     "Balance your CPU and GPU. For gaming, prioritize the GPU; for productivity, the CPU."),

    ("cloud storage google drive onedrive dropbox",
     "Google Drive is best for collaboration, OneDrive integrates well with Windows, Dropbox is simple and fast."),

    ("keyboard shortcuts productivity tips",
     "Use Ctrl+C/V for copy/paste, Alt+Tab to switch apps, and Ctrl+Shift+T to reopen closed tabs."),

    ("virus malware protection antivirus",
     "Keep Windows Defender active and avoid downloading unknown files or clicking suspicious links."),

    ("upgrade ram ssd speed boost",
     "Adding an SSD gives the biggest speed improvement; RAM helps with multitasking."),

    ("gaming fps low performance",
     "Lower shadows and anti‑aliasing settings — they impact performance the most."),

    ("ai artificial intelligence machine learning",
     "AI uses data to learn patterns and make predictions or generate content."),

    ("coding error bug fix",
     "Read the error message carefully — it usually tells you exactly where the issue is."),

    ("python install pip module",
     "Use 'pip install module_name' in your terminal to install Python packages."),

    ("privacy security online safety",
     "Use strong passwords, enable 2FA, and avoid reusing the same password across sites."),

    ("bluetooth not connecting device",
     "Remove the device from Bluetooth settings and pair it again after restarting both devices."),

    ("screen flicker monitor issue",
     "Check the cable connection and set the refresh rate to at least 60Hz."),

    ("storage full phone pc",
     "Delete unused apps, clear cache, and move photos/videos to cloud storage."),

    ("best browser chrome edge firefox",
     "Chrome is fast, Edge uses less RAM, Firefox is great for privacy."),

    ("usb not detected drive",
     "Try another port, update USB drivers, or check Disk Management for unassigned drives."),

    ("overheating pc laptop fan loud",
     "Clean dust from vents and use a cooling pad to improve airflow."),

    ("email spam phishing scam",
     "Never click unknown links. Check the sender address and avoid giving personal info."),

    ("smartphone tips battery life",
     "Enable battery saver, turn off 5G when not needed, and avoid full 0–100% cycles."),

    ("router setup improve speed",
     "Place your router in the center of your home and away from walls or metal objects."),

    ("dark mode enable benefits",
     "Dark mode reduces eye strain and saves battery on OLED screens."),

    ("file backup external drive cloud",
     "Use both: cloud for safety, external drive for fast local backups."),

    ("coding beginner tips",
     "Start small, practice daily, and read other people's code to learn patterns."),

    ("ai chatbot how works",
     "It predicts the next best response based on patterns learned from large datasets."),

    ("tech news updates trends",
     "AI, cybersecurity, and cloud computing are the fastest‑growing tech fields right now."),

    ("pc won't turn on no power",
     "Check the power cable, try another outlet, and ensure the PSU switch is on."),

    ("phone storage optimize",
     "Clear app cache, delete duplicate photos, and use cloud sync for media."),

    ("best free apps tools",
     "For notes: Notion. For editing: GIMP. For coding: VS Code."),

    ("monitor resolution 1080p 1440p 4k",
     "1440p is the best balance of clarity and performance for most users."),

    ("vpn what is why use",
     "A VPN encrypts your connection and hides your IP for privacy and security."),

    ("ssd vs hdd difference",
     "SSDs are much faster and silent; HDDs are cheaper and good for large storage."),

    ("keyboard mechanical vs membrane",
     "Mechanical keyboards feel better and last longer, but are louder and more expensive."),

    ("smart home devices setup", "Start with a smart speaker, smart bulbs, and a smart plug for easy automation."),

    ("coding project ideas beginner", "Try a calculator app, a to‑do list, or a simple chatbot."),

    ("tech support help troubleshoot", "Tell me the issue and I’ll guide you step by step to fix it."),

    ("hello hi hey yo",
     "Hello! How can I assist you today?"),

    ("good morning afternoon evening",
     "Hope you're having a great day! What can I help you with?"),

    ("how are you whats up",
     "I'm doing great and ready to help you with anything tech‑related."),

    ("nice to meet you pleasure meeting",
     "Nice to meet you too! Feel free to ask me anything."),

    ("thank you thanks appreciate it",
     "You're welcome! Let me know if you need anything else."),

    ("bye goodbye see you later",
     "Goodbye! Have a great day and come back anytime."),

    ("repeat again say again what did you say",
     "Sure, I can repeat or clarify anything you need."),

    ("can you help assist support",
     "Of course! Tell me what you need help with."),

    ("sorry my bad apologies",
     "No worries at all — everything is fine. How can I assist you?"),
]

question_texts = [q for q, a in qa_pairs]
question_embeddings = model.encode(question_texts, convert_to_tensor=True)

THRESHOLD = 0.3

def get_response(user_input):
    input_embedding = model.encode(user_input, convert_to_tensor=True)
    similarities = util.cos_sim(input_embedding, question_embeddings)[0]
    best_idx = similarities.argmax().item()
    best_score = similarities[best_idx].item()

    if best_score < THRESHOLD:
        return best_score, "Sorry, I don't understand. Try asking about pc's , consoles or anything digital!"

    return best_score , qa_pairs[best_idx][1]


class ChatbotUI:
    def __init__(self,root):
        self.root = root
        self.root.title("Recipe Chatbot")
        self.root.geometry("500x600")
        self.root.configure(bg="#2E2E2E")

        tk.Label(
            root, text="Tech Support Chatbot", font=("Helvetica",16,"bold"),
            fg="#FFFFFF", bg="#2E2E2E"
        ).pack(pady=10)


        self.chat_area = scrolledtext.ScrolledText(
            root, wrap=tk.WORD, height=20, width=50, font=("Arial", 11),
            bg="#3C3C3C", fg="#E0E0E0", insertbackground="white"
        )
        self.chat_area.pack(pady=10, padx=10)
        self.chat_area.insert(tk.END,
                              "Welcome to the Tech Support Chatbot!\n"
                              "Ask about tech problems")
        self.chat_area.config(state='disabled')

        input_frame = tk.Frame(root, bg="#2E2E2E")
        input_frame.pack(pady=5)

        self.input_field = tk.Entry(
            input_frame, width=40, font=("Arial",11), bg="#4A4A4A", fg="#FFFFFF",
            insertbackground="white"
        )
        self.input_field.pack(side=tk.LEFT, padx=5)
        self.input_field.bind("<Return>", self.send_message)

        tk.Button(
            input_frame, text="Send", command=self.send_message, font=("Arial", 11),
        bg="#4CAF50" , fg="#FFFFFF", activebackground="#D32F2F"
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            root,text="Clear Chat", command=self.clear_chat, font=("Arial", 11),
            bg="#F44336", fg="#FFFFFF", activebackground="#D32F2F"
        ).pack(pady=5)

    def send_message(self, event=None):
        user_input = self.input_field.get().strip()
        if not user_input:
            return

        score, response = get_response(user_input)
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, f"\nYou: {user_input}\n")
        self.chat_area.insert(tk.END, f"Match confidence: {score:2f}\n")
        self.chat_area.insert(tk.END, f"Bot: {response}\n")
        self.chat_area.config(state='disabled')
        self.chat_area.see(tk.END)
        self.input_field.delete(0,tk.END)

    def clear_chat(self):
        self.chat_area.config(state='normal')
        self.chat_area.delete(1.0, tk.END)
        self.chat_area.insert(tk.END,
                              "Welcome to the Tech Support Chatbot!\n"
                              "Ask about tech problems\n")
        self.chat_area.config(state='disabled')

def main():
    root=tk.Tk()
    app = ChatbotUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
