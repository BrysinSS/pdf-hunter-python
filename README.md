\# PDF-Hunter (Python)



PDF-Hunter is a Python tool for automatically finding PDF versions of scientific publications based on a list of articles provided in JSON format.  

The system checks multiple open-access sources and selects the best available PDF.



\## Features



\- Loads articles from `input/articles.json`

\- Searches for PDFs across multiple repositories:

&nbsp; - arXiv

&nbsp; - HAL (hal.archives-ouvertes.fr)

&nbsp; - Semantic Scholar (S2)

&nbsp; - Unpaywall

\- Merges results by priority to select the best PDF

\- Saves final results as `output/articles\_pdf\_results.csv`



\## Project Structure



pdf\_hunter\_python/

├── src/

│ ├── pdf\_hunter.py

│ ├── fetch\_arxiv.py

│ ├── fetch\_hal.py

│ ├── fetch\_s2.py

│ ├── fetch\_unpaywall.py

│ ├── merge\_logic.py

│ ├── utils.py

│ ├── models.py

│ └── config.py (optional)

├── input/

│ └── articles.json

├── output/

│ └── articles\_pdf\_results.csv

├── README.md

└── requirements.txt







\## Requirements



Python 3.10+



Dependencies:



requests

pandas





Install with:



pip install -r requirements.txt





\## Input File Format



`input/articles.json` must contain an array of article entries:



\[

{

"title": "Article title",

"doi": "10.1234/abcd",

"url": "https://example.com",

"canonical\_doi": "10.1234/abcd"

}

]





\## How to Run



1\. Install dependencies:



pip install -r requirements.txt



2\. Place `articles.json` into the `input/` directory.



3\. Run the parser:



python src/pdf\_hunter.py





4\. Results will be generated in:



output/articles\_pdf\_results.csv





\## Notes



\- All requests use official public APIs of the respective services.

\- The project can be extended with additional PDF sources if needed.

