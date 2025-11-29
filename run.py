from app import create_app

app = create_app("development")

if __name__ == "__main__":
    port = app.config.get("PORT", 9000)
    print(f"Server running: http://127.0.0.1:{port}")
    app.run(host="0.0.0.0", port=port, debug=True)
