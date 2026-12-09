Grazioso Salvare Dashboard
CS 340 Project Two README | Jim Misel
Project Overview
The goal of this project was to build a dashboard for Grazioso Salvare that helps staff find dogs that may be good candidates for search and rescue training. The dashboard uses animal outcome records from the Austin Animal Center. Staff can view the shelter records, select a rescue type, and see the results in a table, a breed chart, and a location map.
Required Functionality
The dashboard starts with all animal records. The radio buttons allow the user to select Water Rescue, Mountain or Wilderness Rescue, Disaster or Individual Tracking, or Reset. Each rescue option uses the breed, sex, and age requirements from the dashboard specifications. The table supports sorting, filtering, pagination, and single-row selection. The pie chart shows the distribution of animal breeds in the table. The map uses the selected animal’s latitude and longitude. Reset returns the dashboard to the original unfiltered view. My name and the Grazioso Salvare logo appear at the top, and the logo links to the SNHU website.
Tools and Technologies
MongoDB stores the animal records as documents. I used it because its document structure works well with Python dictionaries and makes it easy to query fields such as breed, sex, and age. PyMongo connects Python to MongoDB. My AnimalShelter CRUD module from Project One handles database access and returns the results as a list.
Dash and JupyterDash provide the dashboard layout and callbacks. In the model-view-controller (MVC) design, MongoDB is the model, the table and charts are the view, and the callbacks and CRUD module handle the controller logic. Pandas organizes query results into data frames. Plotly Express creates the pie chart, and Dash Leaflet displays the map. I used Jupyter Notebook in Codio to run and test the application.
Development Steps and Challenges
I started with my Module Six Milestone and the Project Two starter notebook. I reused the existing CRUD module, table, and map structure. I added the logo, rescue radio buttons, three MongoDB queries, and a pie chart callback. Each query combines the minimum and maximum age in the same field so that both limits apply.
One challenge was the MongoDB _id field, which contains an ObjectId that the data table cannot display directly. I removed that column from the data frame. Another challenge was keeping the selected row valid when the filter changed. I reset the row and page and added checks for empty results. I also used named location fields instead of fixed column numbers for the map.
Steps to Reproduce the Project
1. Open the CS 340 Codio project. Make sure MongoDB is running and the aac database and animals collection from Project One are available. If starting with the CSV file, follow the Project One import instructions and make sure age and location fields are numeric.
2. Place ProjectTwoDashboard.ipynb and CRUD_Python_Module.py in the same folder. Copy the official Grazioso Salvare logo from the course code_files folder into that folder if it is not already available.
3. Use the course Python environment with PyMongo, Pandas, NumPy, Matplotlib, Dash, JupyterDash, Plotly, and Dash Leaflet installed.
4. Open the notebook and make sure the aacuser username and password match the MongoDB account in Codio. Do not publish actual database credentials on GitHub.
5. Run the notebook and open the dashboard link. The application uses port 8051. If an older dashboard is running, stop it before running the notebook again.
6. Select each rescue type, review the table and pie chart, and select an animal to view its location on the map. Select Reset to return to the original animal records.
Testing Results
I ran the dashboard in Codio and captured its initial state, each rescue filter, and Reset. Water Rescue displayed Labrador Retriever Mix records over two pages. Mountain or Wilderness Rescue displayed five dogs, and Disaster or Individual Tracking displayed four. The pie charts changed to match the filtered breeds. Reset restored the unfiltered table and chart. The map marker is visible in the initial, water, mountain, and reset views. In the disaster screenshot, the map loads but the marker is outside the visible map area. The unfiltered pie chart is crowded because the data contains many breeds.
References and Resources
MongoDB: https://www.mongodb.com/docs/
PyMongo: https://pymongo.readthedocs.io/
Dash: https://dash.plotly.com/
JupyterDash: https://github.com/plotly/jupyter-dash
Pandas: https://pandas.pydata.org/docs/
Plotly Express: https://plotly.com/python/plotly-express/
Dash Leaflet: https://www.dash-leaflet.com/
Course materials: CS 340 Project Two Guidelines and Rubric, Dashboard Specifications Document, Austin Animal Center Outcomes CSV, starter notebook, and Module Six Milestone.
