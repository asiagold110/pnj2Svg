import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image
import subprocess
import os
import tempfile
from pathlib import Path

class PNGtoSVGConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("PNG to SVG Converter - دقت بالا")
        self.root.geometry("600x700")
        self.root.resizable(False, False)
        
        self.input_file = None
        self.output_file = None
        
        self.setup_ui()
        
    def setup_ui(self):
        # Header
        header = tk.Label(
            self.root, 
            text="تبدیل PNG به SVG", 
            font=("Arial", 18, "bold"),
            pady=20
        )
        header.pack()
        
        # Input File Section
        input_frame = tk.LabelFrame(self.root, text="فایل ورودی (PNG)", padx=10, pady=10)
        input_frame.pack(padx=20, pady=10, fill="x")
        
        self.input_label = tk.Label(input_frame, text="فایلی انتخاب نشده", fg="gray")
        self.input_label.pack(side="left", padx=5)
        
        input_btn = tk.Button(
            input_frame, 
            text="انتخاب فایل PNG", 
            command=self.select_input_file,
            bg="#4CAF50",
            fg="white",
            padx=20
        )
        input_btn.pack(side="right", padx=5)
        
        # Settings Section
        settings_frame = tk.LabelFrame(self.root, text="تنظیمات کیفیت", padx=10, pady=10)
        settings_frame.pack(padx=20, pady=10, fill="x")
        
        # Threshold setting
        tk.Label(settings_frame, text="آستانه (Threshold):").grid(row=0, column=0, sticky="w", pady=5)
        self.threshold_var = tk.DoubleVar(value=0.5)
        self.threshold_scale = tk.Scale(
            settings_frame, 
            from_=0.0, 
            to=1.0, 
            resolution=0.01,
            orient="horizontal",
            variable=self.threshold_var,
            length=300
        )
        self.threshold_scale.grid(row=0, column=1, padx=10, pady=5)
        
        # Turdsize setting (suppress speckles)
        tk.Label(settings_frame, text="حذف نقاط کوچک (Turdsize):").grid(row=1, column=0, sticky="w", pady=5)
        self.turdsize_var = tk.IntVar(value=2)
        self.turdsize_entry = tk.Entry(settings_frame, textvariable=self.turdsize_var, width=10)
        self.turdsize_entry.grid(row=1, column=1, sticky="w", padx=10, pady=5)
        
        # Alphamax setting (corner threshold)
        tk.Label(settings_frame, text="دقت گوشه‌ها (Alphamax):").grid(row=2, column=0, sticky="w", pady=5)
        self.alphamax_var = tk.DoubleVar(value=1.0)
        self.alphamax_scale = tk.Scale(
            settings_frame, 
            from_=0.0, 
            to=1.34, 
            resolution=0.01,
            orient="horizontal",
            variable=self.alphamax_var,
            length=300
        )
        self.alphamax_scale.grid(row=2, column=1, padx=10, pady=5)
        
        # Opticurve setting
        self.opticurve_var = tk.BooleanVar(value=True)
        tk.Checkbutton(
            settings_frame, 
            text="بهینه‌سازی منحنی‌ها (Opticurve)",
            variable=self.opticurve_var
        ).grid(row=3, column=0, columnspan=2, sticky="w", pady=5)
        
        # Output tolerance
        tk.Label(settings_frame, text="تلرانس خروجی (Opttolerance):").grid(row=4, column=0, sticky="w", pady=5)
        self.opttolerance_var = tk.DoubleVar(value=0.2)
        self.opttolerance_entry = tk.Entry(settings_frame, textvariable=self.opttolerance_var, width=10)
        self.opttolerance_entry.grid(row=4, column=1, sticky="w", padx=10, pady=5)
        
        # Progress Bar
        self.progress = ttk.Progressbar(self.root, mode='indeterminate')
        self.progress.pack(padx=20, pady=10, fill="x")
        
        # Status Label
        self.status_label = tk.Label(self.root, text="", fg="blue")
        self.status_label.pack(pady=5)
        
        # Convert Button
        convert_btn = tk.Button(
            self.root, 
            text="تبدیل به SVG", 
            command=self.convert,
            bg="#2196F3",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=30,
            pady=10
        )
        convert_btn.pack(pady=20)
        
        # Info Label
        info_label = tk.Label(
            self.root, 
            text="توجه: برای دقت بالا، potrace باید نصب باشد\npip install pillow\nsudo apt install potrace (Linux) یا از potrace.sourceforge.net دانلود کنید",
            fg="gray",
            font=("Arial", 8),
            justify="center"
        )
        info_label.pack(pady=10)
        
    def select_input_file(self):
        filename = filedialog.askopenfilename(
            title="انتخاب فایل PNG",
            filetypes=[("PNG files", "*.png"), ("All files", "*.*")]
        )
        if filename:
            self.input_file = filename
            self.input_label.config(text=os.path.basename(filename), fg="black")
            
    def convert(self):
        if not self.input_file:
            messagebox.showerror("خطا", "لطفاً ابتدا یک فایل PNG انتخاب کنید")
            return
            
        # Select output file
        self.output_file = filedialog.asksaveasfilename(
            title="ذخیره فایل SVG",
            defaultextension=".svg",
            filetypes=[("SVG files", "*.svg")]
        )
        
        if not self.output_file:
            return
            
        self.progress.start()
        self.status_label.config(text="در حال تبدیل...")
        self.root.update()
        
        try:
            # Convert PNG to BMP (potrace needs BMP input)
            img = Image.open(self.input_file)
            
            # Convert to grayscale for better tracing
            if img.mode != 'L':
                img = img.convert('L')
            
            # Create temporary BMP file
            with tempfile.NamedTemporaryFile(suffix='.bmp', delete=False) as tmp:
                tmp_bmp = tmp.name
                img.save(tmp_bmp, 'BMP')
            
            # Build potrace command with high accuracy settings
            cmd = ['potrace']
            cmd.extend(['-b', 'svg'])  # SVG backend
            cmd.extend(['-k', str(self.threshold_var.get())])  # Threshold
            cmd.extend(['-t', str(self.turdsize_var.get())])  # Turdsize
            cmd.extend(['-a', str(self.alphamax_var.get())])  # Alphamax
            
            if self.opticurve_var.get():
                cmd.extend(['-O', str(self.opttolerance_var.get())])  # Opticurve with tolerance
            
            cmd.extend(['-o', self.output_file])  # Output file
            cmd.append(tmp_bmp)  # Input file
            
            # Run potrace
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            # Clean up temp file
            os.unlink(tmp_bmp)
            
            self.progress.stop()
            
            if result.returncode == 0:
                self.status_label.config(text="تبدیل با موفقیت انجام شد!", fg="green")
                messagebox.showinfo("موفقیت", f"فایل SVG با موفقیت ذخیره شد:\n{self.output_file}")
            else:
                error_msg = result.stderr if result.stderr else "خطای ناشناخته"
                self.status_label.config(text="خطا در تبدیل", fg="red")
                messagebox.showerror("خطا", f"خطا در تبدیل:\n{error_msg}\n\nاطمینان حاصل کنید که potrace نصب شده است.")
                
        except FileNotFoundError:
            self.progress.stop()
            self.status_label.config(text="خطا: potrace یافت نشد", fg="red")
            messagebox.showerror(
                "خطا", 
                "potrace یافت نشد!\n\nلطفاً potrace را نصب کنید:\n"
                "Linux/Mac: sudo apt install potrace\n"
                "Windows: از potrace.sourceforge.net دانلود کنید"
            )
        except Exception as e:
            self.progress.stop()
            self.status_label.config(text="خطا در تبدیل", fg="red")
            messagebox.showerror("خطا", f"خطا در تبدیل:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = PNGtoSVGConverter(root)
    root.mainloop()