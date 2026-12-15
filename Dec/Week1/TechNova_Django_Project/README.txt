TECHNOVA SOLUTIONS - DJANGO PROJECT

1. Open a terminal in this folder.
2. Create and activate a virtual environment:

   python -m venv env
   env\Scripts\activate

3. Install dependencies:

   pip install -r requirements.txt

4. Move into the Django project folder:

   cd myWebsite

5. Apply database migrations:

   python manage.py migrate

6. Start the website on port 5000:

   python manage.py runserver 5000

Open these addresses in your browser:
Home:     http://127.0.0.1:5000/
About:    http://127.0.0.1:5000/about/
Services: http://127.0.0.1:5000/services/
Contact:  http://127.0.0.1:5000/contact/

The env virtual environment is not included in this ZIP.
