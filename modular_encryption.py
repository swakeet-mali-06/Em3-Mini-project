import tkinter as tk
from tkinter import ttk, messagebox
import random
import math

class ModularEncryptionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Modular Arithmetic Encryption - Main Menu")
        self.root.geometry("600x500")
        self.root.configure(bg="#8B5CF6")
        
        # Valid keys (coprime with 26)
        self.valid_keys = [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]
        
        self.create_main_menu()
    
    def gcd(self, a, b):
        """Calculate Greatest Common Divisor"""
        while b != 0:
            a, b = b, a % b
        return a
    
    def mod_inverse(self, a, m):
        """Calculate modular inverse using Extended Euclidean Algorithm"""
        a = a % m
        for x in range(1, m):
            if (a * x) % m == 1:
                return x
        return 1
    
    def create_main_menu(self):
        """Create the main menu window"""
        # Clear any existing widgets
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.root.title("Modular Arithmetic Encryption - Main Menu")
        self.root.geometry("600x500")
        
        # Header
        header_frame = tk.Frame(self.root, bg="#8B5CF6")
        header_frame.pack(fill=tk.X, pady=40)
        
        title_label = tk.Label(header_frame, 
                              text="🔐 Modular Encryption System",
                              font=("Arial", 28, "bold"),
                              bg="#8B5CF6",
                              fg="white")
        title_label.pack()
        
        subtitle_label = tk.Label(header_frame,
                                 text="Secure your messages using mathematical cryptography",
                                 font=("Arial", 12),
                                 bg="#8B5CF6",
                                 fg="white")
        subtitle_label.pack(pady=10)
        
        # Menu Container
        menu_frame = tk.Frame(self.root, bg="white", relief=tk.RAISED, bd=3)
        menu_frame.pack(padx=50, pady=30, fill=tk.BOTH, expand=True)
        
        menu_title = tk.Label(menu_frame, 
                             text="Choose an Operation",
                             font=("Arial", 18, "bold"),
                             bg="white",
                             fg="#8B5CF6")
        menu_title.pack(pady=30)
        
        # Encrypt Button
        encrypt_btn = tk.Button(menu_frame, 
                               text="🔒 ENCRYPT MESSAGE",
                               font=("Arial", 16, "bold"),
                               bg="#8B5CF6", 
                               fg="white",
                               command=self.open_encrypt_window,
                               cursor="hand2", 
                               relief=tk.FLAT, 
                               padx=40, 
                               pady=20,
                               width=25)
        encrypt_btn.pack(pady=15)
        
        # Decrypt Button
        decrypt_btn = tk.Button(menu_frame, 
                               text="🔓 DECRYPT MESSAGE",
                               font=("Arial", 16, "bold"),
                               bg="#EC4899", 
                               fg="white",
                               command=self.open_decrypt_window,
                               cursor="hand2", 
                               relief=tk.FLAT, 
                               padx=40, 
                               pady=20,
                               width=25)
        decrypt_btn.pack(pady=15)
        
        # Info Section
        info_frame = tk.Frame(self.root, bg="#8B5CF6")
        info_frame.pack(fill=tk.X, pady=20)
        
        info_label = tk.Label(info_frame, 
                             text="Formula: C = (P × k) mod 26  |  P = (C × k⁻¹) mod 26",
                             font=("Arial", 10),
                             bg="#8B5CF6",
                             fg="white")
        info_label.pack()
    
    def open_encrypt_window(self):
        """Open the encryption window"""
        encrypt_win = tk.Toplevel(self.root)
        encrypt_win.title("Encrypt Message")
        encrypt_win.geometry("700x650")
        encrypt_win.configure(bg="#8B5CF6")
        
        # Header
        header_frame = tk.Frame(encrypt_win, bg="#8B5CF6")
        header_frame.pack(fill=tk.X, pady=20)
        
        title_label = tk.Label(header_frame, 
                              text="🔒 Encrypt Your Message",
                              font=("Arial", 24, "bold"),
                              bg="#8B5CF6",
                              fg="white")
        title_label.pack()
        
        # Main Container
        main_frame = tk.Frame(encrypt_win, bg="white", relief=tk.RAISED, bd=2)
        main_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        # Key Section
        key_frame = tk.LabelFrame(main_frame, text="🔑 Encryption Key", 
                                 font=("Arial", 12, "bold"),
                                 bg="white", fg="#8B5CF6", padx=10, pady=10)
        key_frame.pack(fill=tk.X, padx=20, pady=15)
        
        key_input_frame = tk.Frame(key_frame, bg="white")
        key_input_frame.pack(fill=tk.X)
        
        key_entry = tk.Entry(key_input_frame, font=("Arial", 14), width=10)
        key_entry.insert(0, "7")
        key_entry.pack(side=tk.LEFT, padx=5)
        
        def generate_random():
            random_key = random.choice(self.valid_keys)
            key_entry.delete(0, tk.END)
            key_entry.insert(0, str(random_key))
            status_label.config(text=f"Random key generated: {random_key}", fg="#8B5CF6")
        
        random_btn = tk.Button(key_input_frame, text="🎲 Random Key",
                              font=("Arial", 10, "bold"),
                              bg="#EC4899", fg="white",
                              command=generate_random,
                              cursor="hand2", relief=tk.FLAT, padx=10, pady=5)
        random_btn.pack(side=tk.LEFT, padx=5)
        
        info_label = tk.Label(key_frame, 
                             text="Valid keys: 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25",
                             font=("Arial", 9), bg="white", fg="#6B7280")
        info_label.pack(pady=5)
        
        # Message Section
        message_frame = tk.LabelFrame(main_frame, text="📝 Your Message", 
                                     font=("Arial", 12, "bold"),
                                     bg="white", fg="#8B5CF6", padx=10, pady=10)
        message_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        message_text = tk.Text(message_frame, height=6, font=("Arial", 11), 
                              wrap=tk.WORD, relief=tk.SOLID, bd=1)
        message_text.pack(fill=tk.BOTH, expand=True)
        
        # Encrypted Message Section
        encrypted_frame = tk.LabelFrame(main_frame, text="🔐 Encrypted Output", 
                                       font=("Arial", 12, "bold"),
                                       bg="white", fg="#EC4899", padx=10, pady=10)
        encrypted_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        encrypted_text = tk.Text(encrypted_frame, height=6, font=("Courier", 11), 
                                wrap=tk.WORD, relief=tk.SOLID, bd=1, bg="#FDF2F8")
        encrypted_text.pack(fill=tk.BOTH, expand=True)
        
        def copy_encrypted():
            encrypted = encrypted_text.get("1.0", tk.END).strip()
            if encrypted:
                encrypt_win.clipboard_clear()
                encrypt_win.clipboard_append(encrypted)
                status_label.config(text="✓ Encrypted text copied to clipboard!", fg="#10B981")
        
        copy_btn = tk.Button(encrypted_frame, text="📋 Copy to Clipboard",
                            font=("Arial", 9),
                            bg="#EC4899", fg="white",
                            command=copy_encrypted,
                            cursor="hand2", relief=tk.FLAT, padx=10, pady=5)
        copy_btn.pack(pady=5)
        
        # Encrypt Button
        def encrypt():
            try:
                key = int(key_entry.get())
                message = message_text.get("1.0", tk.END).strip()
                
                if not message:
                    messagebox.showwarning("Warning", "Please enter a message to encrypt!")
                    return
                
                if key < 1 or key > 25:
                    messagebox.showerror("Error", "Key must be between 1 and 25!")
                    return
                
                if self.gcd(key, 26) != 1:
                    messagebox.showerror("Error", 
                        f"Key {key} is not coprime with 26!\n\n"
                        f"Valid keys are: {', '.join(map(str, self.valid_keys))}")
                    return
                
                encrypted = ""
                for char in message:
                    if char.isalpha():
                        is_upper = char.isupper()
                        base = ord('A') if is_upper else ord('a')
                        char_code = ord(char) - base
                        encrypted_char = (char_code * key) % 26
                        encrypted += chr(encrypted_char + base)
                    else:
                        encrypted += char
                
                encrypted_text.delete("1.0", tk.END)
                encrypted_text.insert("1.0", encrypted)
                status_label.config(text="✓ Message encrypted successfully!", fg="#10B981")
                
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid numeric key!")
        
        encrypt_btn = tk.Button(main_frame, text="🔒 ENCRYPT NOW",
                               font=("Arial", 13, "bold"),
                               bg="#8B5CF6", fg="white",
                               command=encrypt,
                               cursor="hand2", relief=tk.FLAT, padx=20, pady=12)
        encrypt_btn.pack(fill=tk.X, padx=20, pady=10)
        
        # Status Label
        status_label = tk.Label(main_frame, text="Ready to encrypt",
                               font=("Arial", 10), bg="white", fg="#6B7280")
        status_label.pack(pady=10)
        
        # Back Button
        back_btn = tk.Button(main_frame, text="← Back to Main Menu",
                            font=("Arial", 10),
                            bg="#6B7280", fg="white",
                            command=encrypt_win.destroy,
                            cursor="hand2", relief=tk.FLAT, padx=15, pady=8)
        back_btn.pack(pady=10)
    
    def open_decrypt_window(self):
        """Open the decryption window"""
        decrypt_win = tk.Toplevel(self.root)
        decrypt_win.title("Decrypt Message")
        decrypt_win.geometry("700x650")
        decrypt_win.configure(bg="#EC4899")
        
        # Header
        header_frame = tk.Frame(decrypt_win, bg="#EC4899")
        header_frame.pack(fill=tk.X, pady=20)
        
        title_label = tk.Label(header_frame, 
                              text="🔓 Decrypt Your Message",
                              font=("Arial", 24, "bold"),
                              bg="#EC4899",
                              fg="white")
        title_label.pack()
        
        # Main Container
        main_frame = tk.Frame(decrypt_win, bg="white", relief=tk.RAISED, bd=2)
        main_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        # Key Section
        key_frame = tk.LabelFrame(main_frame, text="🔑 Decryption Key", 
                                 font=("Arial", 12, "bold"),
                                 bg="white", fg="#EC4899", padx=10, pady=10)
        key_frame.pack(fill=tk.X, padx=20, pady=15)
        
        key_input_frame = tk.Frame(key_frame, bg="white")
        key_input_frame.pack(fill=tk.X)
        
        key_entry = tk.Entry(key_input_frame, font=("Arial", 14), width=10)
        key_entry.insert(0, "7")
        key_entry.pack(side=tk.LEFT, padx=5)
        
        def generate_random():
            random_key = random.choice(self.valid_keys)
            key_entry.delete(0, tk.END)
            key_entry.insert(0, str(random_key))
            status_label.config(text=f"Random key generated: {random_key}", fg="#EC4899")
        
        random_btn = tk.Button(key_input_frame, text="🎲 Random Key",
                              font=("Arial", 10, "bold"),
                              bg="#8B5CF6", fg="white",
                              command=generate_random,
                              cursor="hand2", relief=tk.FLAT, padx=10, pady=5)
        random_btn.pack(side=tk.LEFT, padx=5)
        
        info_label = tk.Label(key_frame, 
                             text="Use the same key that was used for encryption",
                             font=("Arial", 9), bg="white", fg="#6B7280")
        info_label.pack(pady=5)
        
        # Encrypted Message Section
        encrypted_frame = tk.LabelFrame(main_frame, text="🔐 Encrypted Message", 
                                       font=("Arial", 12, "bold"),
                                       bg="white", fg="#EC4899", padx=10, pady=10)
        encrypted_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        encrypted_text = tk.Text(encrypted_frame, height=6, font=("Courier", 11), 
                                wrap=tk.WORD, relief=tk.SOLID, bd=1, bg="#FDF2F8")
        encrypted_text.pack(fill=tk.BOTH, expand=True)
        
        # Decrypted Message Section
        decrypted_frame = tk.LabelFrame(main_frame, text="✅ Decrypted Output", 
                                       font=("Arial", 12, "bold"),
                                       bg="white", fg="#10B981", padx=10, pady=10)
        decrypted_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        decrypted_text = tk.Text(decrypted_frame, height=6, font=("Arial", 11), 
                                wrap=tk.WORD, relief=tk.SOLID, bd=1, bg="#F0FDF4")
        decrypted_text.pack(fill=tk.BOTH, expand=True)
        
        def copy_decrypted():
            decrypted = decrypted_text.get("1.0", tk.END).strip()
            if decrypted:
                decrypt_win.clipboard_clear()
                decrypt_win.clipboard_append(decrypted)
                status_label.config(text="✓ Decrypted text copied to clipboard!", fg="#10B981")
        
        copy_btn = tk.Button(decrypted_frame, text="📋 Copy to Clipboard",
                            font=("Arial", 9),
                            bg="#10B981", fg="white",
                            command=copy_decrypted,
                            cursor="hand2", relief=tk.FLAT, padx=10, pady=5)
        copy_btn.pack(pady=5)
        
        # Decrypt Button
        def decrypt():
            try:
                key = int(key_entry.get())
                encrypted = encrypted_text.get("1.0", tk.END).strip()
                
                if not encrypted:
                    messagebox.showwarning("Warning", "Please enter an encrypted message!")
                    return
                
                if key < 1 or key > 25:
                    messagebox.showerror("Error", "Key must be between 1 and 25!")
                    return
                
                if self.gcd(key, 26) != 1:
                    messagebox.showerror("Error", 
                        f"Key {key} is not coprime with 26!\n\n"
                        f"Valid keys are: {', '.join(map(str, self.valid_keys))}")
                    return
                
                key_inv = self.mod_inverse(key, 26)
                decrypted = ""
                
                for char in encrypted:
                    if char.isalpha():
                        is_upper = char.isupper()
                        base = ord('A') if is_upper else ord('a')
                        char_code = ord(char) - base
                        decrypted_char = (char_code * key_inv) % 26
                        decrypted += chr(decrypted_char + base)
                    else:
                        decrypted += char
                
                decrypted_text.delete("1.0", tk.END)
                decrypted_text.insert("1.0", decrypted)
                status_label.config(text="✓ Message decrypted successfully!", fg="#10B981")
                
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid numeric key!")
        
        decrypt_btn = tk.Button(main_frame, text="🔓 DECRYPT NOW",
                               font=("Arial", 13, "bold"),
                               bg="#EC4899", fg="white",
                               command=decrypt,
                               cursor="hand2", relief=tk.FLAT, padx=20, pady=12)
        decrypt_btn.pack(fill=tk.X, padx=20, pady=10)
        
        # Status Label
        status_label = tk.Label(main_frame, text="Ready to decrypt",
                               font=("Arial", 10), bg="white", fg="#6B7280")
        status_label.pack(pady=10)
        
        # Back Button
        back_btn = tk.Button(main_frame, text="← Back to Main Menu",
                            font=("Arial", 10),
                            bg="#6B7280", fg="white",
                            command=decrypt_win.destroy,
                            cursor="hand2", relief=tk.FLAT, padx=15, pady=8)
        back_btn.pack(pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = ModularEncryptionApp(root)
    root.mainloop()