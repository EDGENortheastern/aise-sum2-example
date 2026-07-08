# Cohort Compass 🧭

🔗 **Live app:** [https://aise-sum2-example.onrender.com/](https://aise-sum2-example.onrender.com/)

## Product Proposal

A [Flask](https://flask.palletsprojects.com/en/stable/), [Plotly](https://docs.plotly.com/) and [MongoDB](https://www.mongodb.com/docs/) web application that lets students register, log in, and submit the postcode where they usually live. The app groups those postcodes by Local Authority District (LAD) (England only 🏴󠁧󠁢󠁥󠁮󠁧󠁿) and shows an aggregated Plotly map of how many students come from each district. Individual postcodes are never shown publicly.

### Business case

The project team work for a higher education institution with students based across the country. Welcome Weeks bring cohorts together (Zoom-based), but students may still feel isolated if they do not know who lives nearby. The app aims to help students identify local peers while protecting individual privacy.

The MVP should serve two purposes:

- a teaching example of a full-stack project
- a potential Welcome Week activity for students who are spread across different geographic areas

### In scope

- Student registration
- Student login
- Postcode submission
- MongoDB storage
- Local Authority District grouping
- Plotly map showing aggregated student numbers per district
- Hover interaction showing the student count for a district
- Plain HTML and CSS interface

### Out of scope

- Institutional email validation (restricting sign-up to a specific institution)
- Automatic emails introducing students from the same area
- Sharing student contact details
- Showing individual postcode points on the map
- Complex frontend frameworks
- Admin dashboards
- Multiple levels of access

Note that institutional email validation is intentionally **out of scope for the MVP**. Sign-up is open for now; validating that a user belongs to the institution is a future concern.

### Future stretch features

These are ideas for later and are not committed:

- Validating sign-up against institutional email addresses
- Emailing students at the end of Welcome Week with details of others in the same Local Authority District, so they can find each other and communicate (this same-area introduction feature is a stretch goal, not part of the MVP)
- Multiple levels of access (for example, student and admin roles)

## Data and privacy note

Individual postcodes must never be displayed publicly. Postcodes are collected only to group students into Local Authority Districts, and the map shows **aggregated counts per district** — never individual points or addresses. Personal data is kept to the minimum needed for the MVP.

## User Documentation

🚧 TBA

## Technical Documentation

## Tech stack

- [Flask](https://flask.palletsprojects.com/en/stable/)
- [Python](https://docs.python.org/3/)
- [MongoDB](https://www.mongodb.com/docs/)
- [Plotly](https://plotly.com/python/)
- [HTML](https://developer.mozilla.org/en-US/docs/Web/HTML)
- [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS)
- [Render](https://render.com/docs)

### Helper tech libraries

Supporting libraries installed via `requirements.txt`:

- [PyMongo](https://pymongo.readthedocs.io/en/stable/) — MongoDB driver for Python
- [dnspython](https://www.dnspython.org/) — lets PyMongo resolve `mongodb+srv://` Atlas URLs
- [python-dotenv](https://saurabh-kumar.com/python-dotenv/) — loads the connection string from a local `.env` file

### Prerequisites

Before running the app, make sure you have:

- Python 3 installed
- Git installed
- MongoDB running locally, or access to a MongoDB Atlas connection string

### 1. Clone the Repository

```bash
git clone git@github.com:EDGENortheastern/aise-sum2-example.git
cd aise-sum2-example
```

### 2. Create a Virtual Environment

Create a virtual environment in the project folder for Windows:

```bash
python -m venv venv
```

or macOS or Linux:

```bash
python3 -m venv venv
```

### 3. Activate the Virtual Environment

On macOS or Linux:

```bash
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

### 4. Install the Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### 5. Configure MongoDB

The app uses MongoDB to store user and postcode data.

By default, the app expects MongoDB to run locally at:

```text
mongodb://localhost:27017
```

If you are using MongoDB Atlas, add your MongoDB connection string as an environment variable.

On macOS or Linux:

```bash
export MONGO_URI="your-mongodb-connection-string"
```

On Windows PowerShell:

```powershell
$env:MONGO_URI="your-mongodb-connection-string"
```

### 6. Run the App

Start the Flask development server:

```bash
flask run
```

### 7. Open the App

Open the app in your browser:

```text
http://localhost:5000
```

The app should now be running locally.

## Design

The design process started with choosing Foundations primitives...

![Foundations](docs/assets/foundations.png)

**Figure X3: Choosing Render Web Service Option.**

## Planning and Requirements

🚧 TBC

## Full-Stack Development

The project started by setting up the backend foundation. A Python virtual environment was created and Flask was installed as the first dependency, then frozen into `requirements.txt` so anyone cloning the repository can reproduce the same environment. Figure X shows Flask being installed and the dependencies being saved. A minimal Flask application (`app.py`) was then added with a homepage route and a `/health` route, giving a working server that runs locally with `flask run`. This forms the base that later work — the MongoDB connection, authentication, postcode submission and the Plotly map — builds on.

![Installing Flask and freezing requirements.txt](docs/assets/install-flask-requirements.png)

**Figure X: Installing Flask and freezing the project dependencies into `requirements.txt`.**

Running `flask run` starts the development server, and visiting `http://127.0.0.1:5000/` returns the homepage route, which confirms the backend is working. Figure X1 shows the running server in the browser.

![Cohort Compass homepage route running in the local browser](docs/assets/homepage-route-running.png)

**Figure X1: The Cohort Compass homepage route responding at `127.0.0.1:5000`.**

MongoDB Atlas was then prepared as the database layer for the application. Figure X5 shows a database called `cohort_compass` was created, with a `users` collection to store user records submitted through the Flask application. The [Deployment to Render](#deployment-to-render) section describes how it was deployed.

![MongoDB Atlas database and users collection](docs/assets/mongodb-users-collection.png)

**Figure X5: The `cohort_compass` database and `users` collection created in MongoDB Atlas.**

With the database in place, the Flask application (`app.py`) was connected to MongoDB using the PyMongo driver, reading the connection string from the `MONGO_URI` environment variable. To confirm the connection worked, a test user was inserted into the `users` collection from the terminal with the following command:

```bash
python -c "from app import db; print(db.users.insert_one({'name': 'test student', 'postcode': 'SW1A 1AA'}).inserted_id)"
```

Figure X7 shows the inserted document appearing in the `users` collection in MongoDB Atlas.

![Test user document in the MongoDB Atlas users collection](docs/assets/test-user.png)

**Figure X7: A test user inserted from the terminal, shown in the `cohort_compass` `users` collection.**

The MongoDB connection string was not written directly into the Flask code. Instead, it was added to Render as an environment variable called `MONGO_URI`. Figure X6 shows the Render environment settings with the value hidden for security. 

![Render environment variable for MongoDB connection](docs/assets/render-mongo-uri-environment-variable.png)

**Figure X6: The `MONGO_URI` environment variable stored securely in Render.**

## Testing

## Deployment and CI/CD

### Deployment to Render

After the Flask application worked locally, the project was deployed to Render as a Python Web Service as shown in Figure X3.

![Render Web Service Option](docs/assets/render-web-service-option.png)

**Figure X3: Choosing Render Web Service Option.**

This moved the app from a local development server to a hosted online service with settings shown in Figure X4.

![Render Web Service Settings](docs/assets/render-web-service-settings.png)

Once deployed, the Render URL was tested in the browser. Visiting the homepage route confirmed that the deployed backend was responding online as shown in Figure X4.

![Deployed Flask app running on Render](docs/assets/render-deployed-app.png)

**Figure X4: The Flask application responding from its deployed Render URL.**

## Evaluation

Figma cannot make font size/weight into variables (it's a known limitation). Lato and type scale (Heading 22, Body 15, etc.) had to be Text Styles, not variables.

## Appendix A

### AI Usage Statement

### Extra evidence

