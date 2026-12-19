Running the TicTacToe App on Android via Termux
This guide walks you through setting up and running a Python Flask application on any Android device using Termux.

Prerequisites
1. Download and install Termux from the Play Store.

2. Ensure you have an active internet connection.

---

Step-by-Step Instructions
1. Install Python

Open Termux and run:

```


pkg install python

```

2. Grant Storage Permissions

To allow Termux to access your device storage:

```

termux-setup-storage

```

3. Navigate to Your Project Directory

Clone your repository or navigate to your project folder:

```

cd storage/shared/Download/<your-project-folder>

```

4. Install Flask

Install Flask using pip:

```

pip install flask

```

5. Run the Flask App

Start your Flask server:

```

python app.py

```

6. Access the App

Open your mobile browser and go to your local server address.
