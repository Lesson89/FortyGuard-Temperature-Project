# FortyGuard Temperature Data Engineering Project

## 1. Project Overview

This project explores the FortyGuard Temperature platform as part of a product evaluation.

The objective is to investigate the Temperature Dashboard, Temperature API, and Model Context Protocol (MCP), while developing practical skills in Python, API integration, data handling, and environmental data analysis.

## 2. Project Objectives

- Explore temperature and environmental data through the FortyGuard Dashboard.
- Investigate heatmap generation and geographic data visualisation.
- Connect to the FortyGuard REST API using Python.
- Understand API authentication and asynchronous task processing.
- Explore the FortyGuard MCP integration.
- Document findings, challenges, and recommendations.

## 3. Tools and Technologies Used

I used Python to work with the FortyGuard API and explore how temperature data can be accessed programmatically. The project was developed in Visual Studio Code.

The main tools and libraries used were:

| Tool | How I used it |
|---|---|
| Python | Writing scripts to connect to the FortyGuard API. |
| Requests | Sending requests to the API and handling responses. |
| python-dotenv | Loading my API key from a local `.env` file. |
| Pandas | Preparing for data analysis and manipulation. |
| Visual Studio Code | Writing, testing and managing the project files. |
| Git | Intended for tracking project changes. |

## 4. Project Folder Structure

I kept the project files organised so that the Python scripts, configuration files and other project resources are easy to find.

```text
FortyGuard-Temperature-Project/
│
├── data/                       # Project data
│
├── scripts/                    # Python scripts
│   ├── create_heatmap.py       # Heatmap API request
│   ├── fortyguard_client.py    # API connection functions
│   └── test_environment.py     # Checks the Python environment
│
├── .env                        # Stores the API key locally
├── .gitignore                  # Prevents private files being tracked
├── README.md                   # Project documentation
└── requirements.txt            # Python dependencies
```

## 5. Temperature Dashboard Testing

I spent time exploring the FortyGuard Temperature Dashboard to understand how it presents temperature and environmental information.

For the initial testing, I selected New York in the United States because the platform's data coverage was limited to US locations.

The main features I explored were:

- **Temperature visualisation:** I viewed the available temperature charts, including a bar chart, normal distribution curve and box plot.
- **Heatmap generation:** I selected a geographic area and generated a temperature heatmap.
- **Area selection:** I used the polygon tool to select an area for analysis. I had to adjust the polygon size to meet the dashboard's area limit.
- **Environmental parameters:** I explored additional measurements such as humidity, heat index, wet-bulb temperature, precipitation and air quality.
- **Solar measurements:** I also viewed Global Horizontal Irradiance (GHI), Direct Normal Irradiance (DNI) and Diffuse Horizontal Irradiance (DHI).

The dashboard helped me understand how geographic temperature data can be presented through visualisations and environmental measurements.

## 6. Environmental Data Results

During the dashboard testing, I selected a location in Hollis Hills, Queens, New York, to examine the environmental measurements available for a selected map tile.

The dashboard displayed the following values:

| Parameter | Result | Unit |
|---|---:|---|
| Heat Index | 5.40 | °C |
| Relative Humidity | 62.52 | % |
| Wet Bulb Globe Temperature | 2.46 | °C |
| Precipitation | 0 | mm/hr |
| Ozone (O₃) | 19.85 | µg/m³ |
| Sulphur Dioxide (SO₂) | 0.98 | µg/m³ |
| Nitrogen Dioxide (NO₂) | 13.87 | µg/m³ |
| Global Horizontal Irradiance | 282.29 | W/m² |
| Direct Normal Irradiance | 698.74 | W/m² |
| Diffuse Horizontal Irradiance | 40.39 | W/m² |

These measurements gave me an opportunity to explore how temperature, humidity, precipitation, air quality and solar radiation are presented together in the dashboard.

The values represent the selected dashboard data, not necessarily live weather conditions.

## 7. REST API Integration

After exploring the dashboard, I moved on to testing the FortyGuard REST API using Python.

I prepared a Python environment in Visual Studio Code and installed the required libraries.

The following steps were completed:

- Created a Python virtual environment.
- Installed the Requests, Pandas and python-dotenv libraries.
- Created a `.env` file to store the API key.
- Used python-dotenv to load the API key into the Python scripts.
- Created a Python client file to handle API requests.
- Tested the API key usage endpoint and successfully retrieved account usage information.

### Heatmap API Testing

I also attempted to generate a heatmap directly through the REST API using Python.

However, the request returned a `403 INVALID_API_KEY` error, even though the account usage endpoint indicated that the API key was active.

I contacted FortyGuard support to investigate the authentication issue. At the time of writing, I am waiting for their response.

The REST API heatmap integration is therefore still under investigation.

## 8. Challenges and Lessons Learned

During this project, I encountered a few challenges that helped me understand API integration and troubleshooting better.

Some of the main lessons were:

- Setting up and managing a Python virtual environment.
- Keeping API credentials separate from the source code.
- Understanding how HTTP requests and API authentication work.
- Reading API error responses and using them to investigate problems.
- Working with geographic data and polygon area restrictions.
- Understanding the difference between dashboard functionality and REST API access.

One of the main challenges was receiving a `403 INVALID_API_KEY` response when requesting a heatmap through the REST API, despite the account usage endpoint recognising the key as active.

This helped me understand that successful authentication with one API endpoint does not necessarily guarantee access to every endpoint.

## 9. Model Context Protocol (MCP)

As part of the evaluation, I also explored the FortyGuard Model Context Protocol (MCP) documentation.

I reviewed the authentication requirements and how MCP can provide AI applications with access to external data and services.

The MCP documentation uses Bearer token authentication, which is different from the API-key header used by the REST API.

Further practical testing of the MCP integration is still required.

## 10. Project Summary

This project gave me practical exposure to the FortyGuard Temperature platform and its available data services.

I successfully explored the Temperature Dashboard, generated a heatmap, examined environmental measurements and set up a Python environment for REST API integration.

I also tested the API usage endpoint and investigated an authentication problem affecting heatmap requests.

The MCP documentation was reviewed, although practical integration testing remains outstanding.

There are still a few areas I would like to complete:

- Resolve the REST API heatmap authentication issue with FortyGuard support.
- Complete practical MCP integration testing.
- Continue testing the available API features.
- Document any additional findings from the testing process.

Overall, this evaluation has helped me improve my understanding of Python, REST APIs, authentication, environmental data and technical troubleshooting.




