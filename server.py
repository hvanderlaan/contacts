from contacts import create_app
from waitress import serve

app: function = create_app()


if __name__ == "__main__":
    # Use this only for debug purposes only
    # this is not secure.
    #app.run(debug=True, host='0.0.0.0', port=12345)
    
    # Use this in production
    serve(app, host='0.0.0.0', port=8080)
