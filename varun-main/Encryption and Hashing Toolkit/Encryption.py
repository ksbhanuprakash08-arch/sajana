import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import base64
import time
import os
from aes_encryption import generate_aes_key, encrypt_aes, decrypt_aes
from rsa_encryption import generate_rsa_keys, encrypt_rsa, decrypt_rsa
from hashing import hash_sha256

class CryptoGuardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CryptoGuard - Secure Encryption Tool")
        self.root.geometry("800x600")
        
        self.aes_key = None
        self.rsa_private_key = None
        self.rsa_public_key = None
        
        self.create_widgets()
    
    def create_widgets(self):
        notebook = ttk.Notebook(self.root)
        notebook.pack(expand=True, fill='both', padx=10, pady=10)
        
        self.create_aes_tab(notebook)
        self.create_rsa_tab(notebook)
        self.create_hash_tab(notebook)
        self.create_comparison_tab(notebook)
    
    def create_aes_tab(self, notebook):
        aes_frame = ttk.Frame(notebook)
        notebook.add(aes_frame, text='AES Encryption')
        
        ttk.Label(aes_frame, text="AES-256 Encryption/Decryption", font=('Arial', 14, 'bold')).pack(pady=10)
        
        input_frame = ttk.Frame(aes_frame)
        input_frame.pack(pady=10, fill='x', padx=20)
        
        ttk.Label(input_frame, text="Input Text:").grid(row=0, column=0, sticky='w')
        self.aes_text_input = scrolledtext.ScrolledText(input_frame, width=60, height=5)
        self.aes_text_input.grid(row=1, column=0, columnspan=3, pady=5)
        
        button_frame = ttk.Frame(aes_frame)
        button_frame.pack(pady=10)
        
        ttk.Button(button_frame, text="Encrypt Text", command=self.aes_encrypt_text).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Decrypt Text", command=self.aes_decrypt_text).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Encrypt File", command=self.aes_encrypt_file).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Decrypt File", command=self.aes_decrypt_file).pack(side='left', padx=5)
        
        ttk.Label(aes_frame, text="Output:").pack(pady=5)
        self.aes_output = scrolledtext.ScrolledText(aes_frame, width=60, height=8, state='disabled')
        self.aes_output.pack(pady=5)
        
        ttk.Label(aes_frame, text="AES Key (Base64):").pack(pady=5)
        self.aes_key_display = ttk.Entry(aes_frame, width=80)
        self.aes_key_display.pack(pady=5)
    
    def create_rsa_tab(self, notebook):
        rsa_frame = ttk.Frame(notebook)
        notebook.add(rsa_frame, text='RSA Encryption')
        
        ttk.Label(rsa_frame, text="RSA-2048 Encryption/Decryption", font=('Arial', 14, 'bold')).pack(pady=10)
        
        button_frame = ttk.Frame(rsa_frame)
        button_frame.pack(pady=10)
        
        ttk.Button(button_frame, text="Generate RSA Keys", command=self.generate_rsa_keys).pack(side='left', padx=5)
        
        input_frame = ttk.Frame(rsa_frame)
        input_frame.pack(pady=10, fill='x', padx=20)
        
        ttk.Label(input_frame, text="Input Text:").grid(row=0, column=0, sticky='w')
        self.rsa_text_input = scrolledtext.ScrolledText(input_frame, width=60, height=5)
        self.rsa_text_input.grid(row=1, column=0, columnspan=3, pady=5)
        
        button_frame2 = ttk.Frame(rsa_frame)
        button_frame2.pack(pady=10)
        
        ttk.Button(button_frame2, text="Encrypt Text", command=self.rsa_encrypt_text).pack(side='left', padx=5)
        ttk.Button(button_frame2, text="Decrypt Text", command=self.rsa_decrypt_text).pack(side='left', padx=5)
        
        ttk.Label(rsa_frame, text="Output:").pack(pady=5)
        self.rsa_output = scrolledtext.ScrolledText(rsa_frame, width=60, height=8, state='disabled')
        self.rsa_output.pack(pady=5)
    
    def create_hash_tab(self, notebook):
        hash_frame = ttk.Frame(notebook)
        notebook.add(hash_frame, text='SHA-256 Hashing')
        
        ttk.Label(hash_frame, text="SHA-256 Hashing", font=('Arial', 14, 'bold')).pack(pady=10)
        
        input_frame = ttk.Frame(hash_frame)
        input_frame.pack(pady=10, fill='x', padx=20)
        
        ttk.Label(input_frame, text="Input Text:").grid(row=0, column=0, sticky='w')
        self.hash_text_input = scrolledtext.ScrolledText(input_frame, width=60, height=5)
        self.hash_text_input.grid(row=1, column=0, columnspan=3, pady=5)
        
        button_frame = ttk.Frame(hash_frame)
        button_frame.pack(pady=10)
        
        ttk.Button(button_frame, text="Hash Text", command=self.hash_text).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Hash File", command=self.hash_file).pack(side='left', padx=5)
        
        ttk.Label(hash_frame, text="SHA-256 Hash:").pack(pady=5)
        self.hash_output = scrolledtext.ScrolledText(hash_frame, width=60, height=5, state='disabled')
        self.hash_output.pack(pady=5)
    
    def create_comparison_tab(self, notebook):
        comp_frame = ttk.Frame(notebook)
        notebook.add(comp_frame, text='Performance Comparison')
        
        ttk.Label(comp_frame, text="Algorithm Performance Comparison", font=('Arial', 14, 'bold')).pack(pady=10)
        
        info_text = """
AES (Symmetric):
- Encryption Speed: Very Fast
- Decryption Speed: Fast
- Security: High
- Key Size: 256 bits
- Suitable for large files

RSA (Asymmetric):
- Encryption Speed: Slow
- Decryption Speed: Slow
- Security: Very High
- Key Size: 2048 bits
- Suitable for key exchange
"""
        self.comparison_output = scrolledtext.ScrolledText(comp_frame, width=70, height=20)
        self.comparison_output.pack(pady=10, padx=20)
        self.comparison_output.insert(tk.END, info_text)
        
        ttk.Button(comp_frame, text="Run Performance Test", command=self.run_performance_test).pack(pady=10)
    
    def aes_encrypt_text(self):
        text = self.aes_text_input.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Warning", "Please enter some text to encrypt!")
            return
        
        start_time = time.time()
        self.aes_key = generate_aes_key()
        ciphertext = encrypt_aes(self.aes_key, text.encode())
        end_time = time.time()
        
        encoded_ciphertext = base64.b64encode(ciphertext).decode()
        encoded_key = base64.b64encode(self.aes_key).decode()
        
        self.update_output(self.aes_output, f"Encrypted Text (Base64):\n{encoded_ciphertext}\n\nTime: {(end_time - start_time)*1000:.4f} ms")
        self.aes_key_display.delete(0, tk.END)
        self.aes_key_display.insert(0, encoded_key)
    
    def aes_decrypt_text(self):
        text = self.aes_text_input.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Warning", "Please enter some text to decrypt!")
            return
        
        if self.aes_key is None:
            key_text = self.aes_key_display.get().strip()
            if key_text:
                try:
                    self.aes_key = base64.b64decode(key_text)
                except:
                    messagebox.showerror("Error", "Invalid AES key!")
                    return
            else:
                messagebox.showwarning("Warning", "No AES key available!")
                return
        
        try:
            ciphertext = base64.b64decode(text)
            start_time = time.time()
            plaintext = decrypt_aes(self.aes_key, ciphertext)
            end_time = time.time()
            self.update_output(self.aes_output, f"Decrypted Text:\n{plaintext.decode()}\n\nTime: {(end_time - start_time)*1000:.4f} ms")
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")
    
    def aes_encrypt_file(self):
        file_path = filedialog.askopenfilename(title="Select File to Encrypt")
        if not file_path:
            return
        
        try:
            with open(file_path, 'rb') as f:
                file_data = f.read()
            
            start_time = time.time()
            self.aes_key = generate_aes_key()
            ciphertext = encrypt_aes(self.aes_key, file_data)
            end_time = time.time()
            
            save_path = filedialog.asksaveasfilename(title="Save Encrypted File", defaultextension=".enc")
            if save_path:
                with open(save_path, 'wb') as f:
                    f.write(ciphertext)
                
                encoded_key = base64.b64encode(self.aes_key).decode()
                self.aes_key_display.delete(0, tk.END)
                self.aes_key_display.insert(0, encoded_key)
                self.update_output(self.aes_output, f"File encrypted successfully!\nSaved to: {save_path}\n\nTime: {(end_time - start_time)*1000:.4f} ms")
        except Exception as e:
            messagebox.showerror("Error", f"Encryption failed: {str(e)}")
    
    def aes_decrypt_file(self):
        file_path = filedialog.askopenfilename(title="Select File to Decrypt")
        if not file_path:
            return
        
        if self.aes_key is None:
            key_text = self.aes_key_display.get().strip()
            if key_text:
                try:
                    self.aes_key = base64.b64decode(key_text)
                except:
                    messagebox.showerror("Error", "Invalid AES key!")
                    return
            else:
                messagebox.showwarning("Warning", "No AES key available!")
                return
        
        try:
            with open(file_path, 'rb') as f:
                ciphertext = f.read()
            
            start_time = time.time()
            plaintext = decrypt_aes(self.aes_key, ciphertext)
            end_time = time.time()
            
            save_path = filedialog.asksaveasfilename(title="Save Decrypted File")
            if save_path:
                with open(save_path, 'wb') as f:
                    f.write(plaintext)
                
                self.update_output(self.aes_output, f"File decrypted successfully!\nSaved to: {save_path}\n\nTime: {(end_time - start_time)*1000:.4f} ms")
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")
    
    def generate_rsa_keys(self):
        start_time = time.time()
        self.rsa_private_key, self.rsa_public_key = generate_rsa_keys()
        end_time = time.time()
        messagebox.showinfo("Success", f"RSA keys generated successfully!\nTime: {(end_time - start_time)*1000:.4f} ms")
    
    def rsa_encrypt_text(self):
        text = self.rsa_text_input.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Warning", "Please enter some text to encrypt!")
            return
        
        if self.rsa_public_key is None:
            messagebox.showwarning("Warning", "Please generate RSA keys first!")
            return
        
        try:
            start_time = time.time()
            ciphertext = encrypt_rsa(self.rsa_public_key, text.encode())
            end_time = time.time()
            
            encoded_ciphertext = base64.b64encode(ciphertext).decode()
            self.update_output(self.rsa_output, f"Encrypted Text (Base64):\n{encoded_ciphertext}\n\nTime: {(end_time - start_time)*1000:.4f} ms")
        except Exception as e:
            messagebox.showerror("Error", f"Encryption failed: {str(e)}")
    
    def rsa_decrypt_text(self):
        text = self.rsa_text_input.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Warning", "Please enter some text to decrypt!")
            return
        
        if self.rsa_private_key is None:
            messagebox.showwarning("Warning", "Please generate RSA keys first!")
            return
        
        try:
            ciphertext = base64.b64decode(text)
            start_time = time.time()
            plaintext = decrypt_rsa(self.rsa_private_key, ciphertext)
            end_time = time.time()
            self.update_output(self.rsa_output, f"Decrypted Text:\n{plaintext.decode()}\n\nTime: {(end_time - start_time)*1000:.4f} ms")
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")
    
    def hash_text(self):
        text = self.hash_text_input.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Warning", "Please enter some text to hash!")
            return
        
        start_time = time.time()
        hashed = hash_sha256(text.encode())
        end_time = time.time()
        
        hash_hex = hashed.hex()
        self.update_output(self.hash_output, f"SHA-256 Hash:\n{hash_hex}\n\nTime: {(end_time - start_time)*1000:.4f} ms")
    
    def hash_file(self):
        file_path = filedialog.askopenfilename(title="Select File to Hash")
        if not file_path:
            return
        
        try:
            with open(file_path, 'rb') as f:
                file_data = f.read()
            
            start_time = time.time()
            hashed = hash_sha256(file_data)
            end_time = time.time()
            
            hash_hex = hashed.hex()
            self.update_output(self.hash_output, f"SHA-256 Hash of {os.path.basename(file_path)}:\n{hash_hex}\n\nTime: {(end_time - start_time)*1000:.4f} ms")
        except Exception as e:
            messagebox.showerror("Error", f"Hashing failed: {str(e)}")
    
    def run_performance_test(self):
        test_data = b"Performance test data " * 1000
        
        aes_start = time.time()
        aes_key = generate_aes_key()
        aes_cipher = encrypt_aes(aes_key, test_data)
        aes_decrypt(aes_key, aes_cipher)
        aes_end = time.time()
        
        rsa_start = time.time()
        rsa_private, rsa_public = generate_rsa_keys()
        rsa_cipher = encrypt_rsa(rsa_public, test_data[:200])
        decrypt_rsa(rsa_private, rsa_cipher)
        rsa_end = time.time()
        
        result = f"""
Performance Test Results:
-------------------------
AES (256-bit):
- Encrypt/Decrypt Time: {(aes_end - aes_start)*1000:.4f} ms
- Data Size: {len(test_data)} bytes

RSA (2048-bit):
- Key Generation/Encrypt/Decrypt Time: {(rsa_end - rsa_start)*1000:.4f} ms
- Data Size: 200 bytes (RSA limit)

Conclusion: AES is significantly faster for large data!
"""
        self.comparison_output.delete("1.0", tk.END)
        self.comparison_output.insert(tk.END, result)
        messagebox.showinfo("Test Complete", "Performance test finished!")
    
    def update_output(self, widget, text):
        widget.config(state='normal')
        widget.delete("1.0", tk.END)
        widget.insert(tk.END, text)
        widget.config(state='disabled')

if __name__ == "__main__":
    root = tk.Tk()
    app = CryptoGuardApp(root)
    root.mainloop()
