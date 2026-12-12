Bioinformatics Project – Gut Microbiota Analysis
 
Project Description
This project aims to analyse the effects of antibiotics on the gut microbiota of mice.
The Python program reads experimental data from a CSV file, filters the data and automatically generates three graphs.
The results compare two groups of mice:
	•	Antibiotic group
	•	Placebo group
 Project Structure
The project contains the following files and folders:
	•	main.py: the main Python program.
	•	input/: contains the original CSV file.
	•	output/: contains the three filtered CSV files.
	•	images/: contains the three generated graphs.
 Requirements
The program requires:
	•	Python 3
	•	Matplotlib
To install Matplotlib, use the following command:
pip install matplotlib
 How to Run the Program
	1.	Place the original CSV file in the input/ folder.
	2.	Name the file data_real-2.csv.
	3.	Make sure the folders input, output and images exist.
	4.	Open a terminal in the project folder.
	5.	Run the program using: python main.py
 
The program automatically processes the data and generates the output files and graphs.
 Generated Files
CSV files
The program generates three filtered CSV files:
	•	colon_data.csv: fecal bacteria data.
	•	ileum_data.csv: ileum bacteria data.
	•	caecum_data.csv: caecum bacteria data.
Graphs
The program generates three graphs:
	•	fecal_bacteria.png: fecal bacteria levels over time.
	•	ileum_boxplot.png: bacteria distribution in the ileum.
	•	caecum_boxplot.png: bacteria distribution in the caecum.
The graphs compare the Antibiotic and Placebo groups.
 Limitations
	•	The input CSV file must have the expected column structure and order.
	•	The input file must be named data_real-2.csv.
	•	The folders input, output and images must already exist.
	•	The program requires positive bacterial counts because it uses the base-10 logarithm.
	•	Each experimental day must contain data for both treatment groups.
The program does not automatically create the required folders