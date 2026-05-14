# YouTube Rewind ⏪ 2024

✨YouTube Rewind is a fun project that gives YouTube users a cool way to look back at their watching habits, kind of like Spotify Wrapped but for YouTube.✨

It takes your watch history and turns it into interesting stats 📊, like your most-watched channels, favorite videos, and how your viewing patterns change over time. You can even see which genres, like gaming or education, you watch the most.

‍💻Built with Streamlit, it’s all about keeping things simple and visually fun with charts, heatmaps, and timelines.

## Installation

To get this project up and running on your local machine, follow these steps:

### Prerequisites

*   Python 3.8+
*   `pip` (Python package installer)

### Steps

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd youtube-rewind-2024 # Replace with your repository name
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    ```

3.  **Activate the virtual environment:**
    *   On macOS/Linux:
        ```bash
        source venv/bin/activate
        ```
    *   On Windows:
        ```bash
        .\venv\Scripts\activate
        ```

4.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### Using Dev Containers

For a standardized and isolated development environment, you can use the provided Dev Container configuration. If you have Docker and VS Code with the Remote - Containers extension installed, simply open the project in a Dev Container. This will automatically set up the environment and install all dependencies.

## Usage

Once the installation is complete, you can run the Streamlit application.

1.  **Ensure your virtual environment is activated.**

2.  **Run the application:**
    ```bash
    streamlit run app.py
    ```

    This will open the application in your web browser, usually at `http://localhost:8501`.

3.  **Upload your `watch-history.json` file:**
    The application requires your YouTube watch history data. Follow the instructions within the app (or below) to download your `watch-history.json` file from [Google Takeout](https://takeout.google.com/u/2/).

    *   **Step 1:** Go to [Google Takeout](https://takeout.google.com/u/2/)
    *   **Step 2:** Deselect all and select only YouTube.
    *   **Step 3:** Select the format as JSON under "Multiple formats" and select history data under "All YouTube data" included.
    *   **Step 4:** Select a suitable destination and export the data.
    *   **Step 5:** Download the data and upload the `watch-history.json` file to the Streamlit app.

4.  **Interact with the application:**
    After uploading the file, the application will process your data and display various statistics and visualizations of your YouTube watching habits.
