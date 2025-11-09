# from app import create_app
# app = create_app()
# if __name__ == "__main__":
# app.ru(debug=True, port=5000)
# from app import create_app, db, migrate  # expose db/migrate
# app = create_app(
# if __name__ == "__main__":
#  app.run(debug=True, port=5000
# from ap import create_app
# app = create_app()
# if __name__ == '__main__':
# app.run(debug=True, port=5000)



# run.py----====Entry point to run thr Flask applicaition.______

from backend.app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, port=5000)

