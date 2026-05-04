import tkinter as tk
from tkinter import filedialog, Label, Button
from PIL import Image, ImageTk
from backend import predict_disease


def open_image():
    global img_label

    file_path = filedialog.askopenfilename(
        filetypes=[("Image files", "*.jpg;*.jpeg;*.png")]
    )

    if file_path:
        try:
            # Load and display image
            img = Image.open(file_path)
            img = img.resize((1000, 1000))
            img_tk = ImageTk.PhotoImage(img)

            img_label.config(image=img_tk, text="")
            img_label.image = img_tk

            # Predict disease
            result, confidence = predict_disease(file_path)

            result_label.config(text=f"Disease: {result}")
            confidence_label.config(text=f"Confidence: {confidence:.2f}%")

        except Exception as e:
            result_label.config(text=f"Error: {str(e)}")
            confidence_label.config(text="")


# Create main window
root = tk.Tk()
root.title("Leaf Disease Detection")
root.geometry("400x500")
root.resizable(False, False)

# Title
title_label = Label(
    root,
    text="Leaf Disease Detection",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=10)

# Image display
img_label = Label(
    root,
    text="No Image Selected",
    width=25,
    height=10,
    bg="lightgray"
)
img_label.pack(pady=10)

# Upload button
open_button = Button(
    root,
    text="Upload Leaf Image",
    command=open_image,
    font=("Arial", 14),
    bg="#4CAF50",
    fg="white"
)
open_button.pack(pady=10)

# Result labels
result_label = Label(
    root,
    text="Disease: ",
    font=("Arial", 14)
)
result_label.pack(pady=10)

confidence_label = Label(
    root,
    text="Confidence: ",
    font=("Arial", 14)
)
confidence_label.pack(pady=10)

# Run app
root.mainloop()