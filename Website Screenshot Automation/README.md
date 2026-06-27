# Website Screenshot Automation

Automatically capture full-page website screenshots, upload them to **Cloudflare R2**, and save the public image URLs back into a CSV file.

## ✨ Features

* 📄 Reads website URLs from a CSV file
* 📸 Captures high-quality full-page screenshots using Playwright
* ☁️ Uploads screenshots to Cloudflare R2
* 🔗 Stores the public image URL in the output CSV
* 🔁 Automatic retry mechanism for failed websites
* ⚡ Fast asynchronous screenshot generation
* 🧹 Automatically creates the screenshots folder if it doesn't exist

---

## Folder Structure

```
website-screenshot-r2/
│
├── screenshots/          # Generated screenshots
├── input.csv             # Input CSV
├── output.csv            # Generated output
│
├── main.py
├── screenshot.py
├── uploader.py
├── config.py
├── test_upload.py
│
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

---

## Requirements

* Python 3.10+
* Playwright
* Cloudflare R2 Bucket

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/website-screenshot-r2.git
cd website-screenshot-r2
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

Install Playwright:

```bash
playwright install
```

---

## Configuration

Copy the example environment file:

```bash
cp .env.example .env
```

Fill in your Cloudflare R2 credentials:

```env
R2_ACCESS_KEY=your_access_key
R2_SECRET_KEY=your_secret_key

ACCOUNT_ID=your_account_id

BUCKET_NAME=your_bucket_name

ENDPOINT_URL=https://xxxxxxxx.r2.cloudflarestorage.com

PUBLIC_URL=https://pub-xxxxxxxx.r2.dev

REGION=auto
```

---

## Input CSV Format

Your input CSV must contain a column named:

| Company Domain |
| -------------- |
| google.com     |
| github.com     |
| openai.com     |
| apple.com      |

Example:

```csv
Company Domain
google.com
github.com
apple.com
openai.com
```

---

## Running the Project

```bash
python main.py
```

The script will:

1. Read every website from `input.csv`
2. Capture a full-page screenshot
3. Upload the screenshot to Cloudflare R2
4. Generate a public URL
5. Save the URL into `output.csv`

---

## Output Example

| Company Domain | Website Image                          |
| -------------- | -------------------------------------- |
| google.com     | https://your-public-url/google_com.png |
| github.com     | https://your-public-url/github_com.png |

---

## Technologies Used

* Python
* Playwright
* Pandas
* Boto3
* Cloudflare R2
* python-dotenv

---

## Notes

* Websites that fail to load are skipped automatically.
* Existing screenshots are overwritten if the filename already exists.
* The script retries failed screenshots before giving up.

---

## Future Improvements

* Command-line arguments for input/output files
* Parallel screenshot processing
* Custom viewport sizes
* JPEG/WebP support
* Automatic compression
* Progress bar
* Logging to file
* Upload folders by date or project

---

## License

This project is licensed under the MIT License.

---

## Author

**Vishal Raghuwanshi**

If you found this project useful, consider giving it a ⭐ on GitHub.
