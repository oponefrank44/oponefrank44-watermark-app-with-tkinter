import tkinter as tk
from tkinter import ttk, filedialog,colorchooser
from PIL import Image, ImageTk, ImageDraw, ImageFont


# watermark application class
class WatermarkApp:
    def __init__(self, root):
        self.root = root
        # Main window configuration
        self.root.title("Watermark Maker")
        self.root.geometry("500x400")
        self.frm = ttk.Frame(root, padding=10)
        self.frm.grid()
        self.label = tk.Label(root)
        self.label.grid(column=0, row=1, padx=10, pady=10)
        self.upload_button = ttk.Button(self.frm, text="Upload Image", command=self.image_uploader)
        self.upload_button.grid(column=0, row=0, padx=10, pady=10)
        
        
        # Additional buttons for different watermark positions (currently disabled)
        
        
        self.pil_image = None
        self.colour_code = (255,255,255)

    def image_uploader(self):
        # Open a file dialog to choose an image
        file_types = [("Image files", "*.png;*.jpg;*.jpeg")]
        path = filedialog.askopenfilename(filetypes=file_types)
        if path:
            self.pil_image = Image.open(path).convert("RGBA")
            img_resized = self.pil_image.resize((400, 400))
            img_tk = ImageTk.PhotoImage(img_resized)
            self.label.configure(image=img_tk)
            self.label.image = img_tk
            self.open_text_editor()
        else:
            print("No file is chosen !! Please choose a file.")
    # text editor window and watermark position buttons
    def open_text_editor(self):
        if not self.pil_image:
            print("No image loaded.")
            return
        editor_window = tk.Toplevel(self.root)
        editor_window.title("Watermark Text Editor")
        tk.Label(editor_window, text="Enter watermark text:").grid(padx=10, pady=5)
        text_entry = tk.Entry(editor_window, width=30)
        text_entry.grid(row=0,column=1,padx=10, pady=5)
        pick_color_btn = ttk.Button(editor_window, text="Pick Color", command=self.color_picker)
        pick_color_btn.grid(row=1, column=1, padx=5, pady=5)
        
        # Watermark position buttons
        left_btn = ttk.Button(editor_window, text="Bottom Left",command=lambda: self.add_watermark(editor_window,text_entry.get(), "left_btn",self.colour_code))
        left_btn.grid(row=1, column=2, padx=5, pady=5)
        right_btn = ttk.Button(editor_window, text="Bottom Right",command=lambda: self.add_watermark(editor_window,text_entry.get(), "right_btn",self.colour_code))
        right_btn.grid(row=2, column=2, padx=5, pady=5)
        center_btn = ttk.Button(editor_window, text="Center",command=lambda: self.add_watermark(editor_window,text_entry.get(), "center_btn",self.colour_code))
        center_btn.grid(row=3, column=2, padx=5, pady=5)
        top_left_btn = ttk.Button(editor_window, text="Top Left",command=lambda: self.add_watermark(editor_window,text_entry.get(), "top_left_btn",self.colour_code))
        top_left_btn.grid(row=4, column=2, padx=5, pady=5)
        top_right_btn = ttk.Button(editor_window, text="Top Right",command=lambda: self.add_watermark(editor_window,text_entry.get(), "top_right_btn",self.colour_code))
        top_right_btn.grid(row=5, column=2, padx=5, pady=5)
        multiple_watermark = ttk.Button(editor_window, text="multiple",command=lambda: self.add_watermark(editor_window,text_entry.get(), "multiple",self.colour_code))
        multiple_watermark.grid(row=6, column=2, padx=5, pady=5)
       
# function to add watermark to the image
    def add_watermark(self, window,watermark_text, position_name,color):
        if not self.pil_image or not watermark_text:
            print("No image or watermark text provided.")
            return
        image = self.pil_image.copy()
        # Handle multiple watermark positions
        if position_name == "multiple":
            # all positions
            positions = ["left_btn", "right_btn", "center_btn", "top_left_btn", "top_right_btn"]
            for pos in positions:
                draw = ImageDraw.Draw(image)
                try:
                    font = ImageFont.truetype("PT_Sans/PTSans-Bold.ttf", 50)
                except:
                    font = ImageFont.load_default()
                position = self.position_watermark(image, pos)
                if position:
                    draw.text(position, watermark_text, fill=(color), font=font)
            image.show()
            save_btn = ttk.Button(window, text="Save Watermarked Image",command=lambda: self.save_watermark(image))
            save_btn.grid(row=7, column=2,padx=10, pady=10)
            
            return
        # Create a drawing context
        draw = ImageDraw.Draw(image)
        # load a font
        try:
            font = ImageFont.truetype("PT_Sans/PTSans-Bold.ttf", 50)
        except:
            font = ImageFont.load_default()
        
        position = self.position_watermark(image, position_name)
        if position:
            
            draw.text(position, watermark_text, fill=(color), font=font)
        else:
            draw.text((50, 80), watermark_text, fill=(color), font=font)
        # show the watermarked image
        image.show()
        # save button to save the watermarked image
        save_btn = ttk.Button(window, text="Save Watermarked Image",command=lambda: self.save_watermark(image))
        save_btn.grid(row=7, column=2,padx=10, pady=10)
        
    
        
        
        
       
    # function to determine watermark position
    def position_watermark(self, image,positon_name="center_btn"):
        
        if not image:
            return None

        # Default position: bottom right
        x = image.width - 150
        y = image.height - 50

        # Check which button is active to determine position
        # left position of watermark
        if positon_name == "left_btn":
            x = 10
            y = image.height - (image.height /4) 
            return (x, y)
        # right position of watermark
        elif positon_name == "right_btn":
            x = image.width - 150
            y = image.height - 50
            return (x, y)
        # center position of watermark
        elif positon_name == "center_btn":
            x = (image.width - 150) / 2
            y = (image.height - 50) / 2
            return (x, y)
        # top left position of watermark
        elif positon_name == "top_left_btn":
            x = 10
            y = 10
            return (x, y)
        # top right position of watermark
        elif positon_name == "top_right_btn":
            x = image.width - (image.height /4) 
            y = 10
            return (x, y)

        return (x, y)
    # function to pick color for watermark text
    def color_picker(self):
        color_code = tk.colorchooser.askcolor(title="Choose color")
        if color_code:
            print(color_code[0])
            self.colour_code=color_code[0]
            return color_code[0]
            
        return self.colour_code  
    # function to save the watermarked image
    def save_watermark(self, image):
        # Open a file dialog to choose save location and format
        save_path = filedialog.asksaveasfilename(defaultextension=".jpg",
                                                 filetypes=[("JPEG files", "*.jpg"), ("PNG files", "*.png")])
        if save_path:
            image = image.convert("RGB")
            image.save(save_path)
            print(f"Image saved to {save_path}")
        root.destroy()
            
        

if __name__ == "__main__":
    # Create the main application window
    root = tk.Tk()
    # Instantiate the WatermarkApp
    app = WatermarkApp(root)
    root.mainloop()
