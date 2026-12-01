
from aplikasi import membuat_aplikasi

app = membuat_aplikasi()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
