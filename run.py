from app import create_app

# Build the Flask app using the factory function.
app = create_app()

if __name__ == "__main__":
    # debug=True gives auto-reload and detailed error pages while developing.
    app.run(debug=True)
