from flask import Flask, render_template, request
import qrcode
import io
import base64

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    qr_base64 = None # Variable to hold our image data
    
    if request.method == 'POST':
        # Get the input text from the HTML form
        user_data = request.form.get('data')
        
        if user_data:
            # 1. Generate the QR code image
            img = qrcode.make(user_data)
            
            # 2. Save the image to a temporary memory buffer (instead of a file)
            buffer = io.BytesIO()
            img.save(buffer, format="PNG")
            
            # 3. Convert the image to a Base64 string so HTML can read it directly
            qr_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')

    # Render the webpage, passing the image data if it exists
    return render_template('index.html', qr_image=qr_base64)

if __name__ == '__main__':
    # Run the app locally
    app.run(debug=True)