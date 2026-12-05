# **Remote Work Trends, Employee Experience and Productivity Dashboard**

## **Project Overview**

This project analyses remote-working trends, employee experiences and productivity using the 2020 and 2021 Remote Work Survey datasets.

The aim is to understand how employees experienced remote work, how productive they felt, what challenges they encountered, and how employer policies influenced remote-working arrangements.

The project uses Python for data preparation and analysis and Microsoft Power BI for interactive dashboard development.

## **Project Objectives**

* Examine remote-working participation and employee preferences.  
* Compare self-reported productivity across the two survey years.  
* Investigate employee experiences and organisational support.  
* Identify common remote-working barriers.  
* Analyse working-time allocation across workplace and remote settings.  
* Evaluate employer policies, hybrid working and future support.

## **Datasets**

| Dataset | Description |
| ----- | ----- |
| `2020_rws.csv` | Remote Work Survey 2020 |
| `2021_rws.csv` | Remote Work Survey 2021 |

The two datasets contain 1,507 and 1,512 responses respectively, giving a combined total of 3,019 respondents.

The surveys contain different questions and response structures. Only comparable variables were standardised for cross-year analysis. Unrelated questions were not combined simply because their names were similar.

## **Tools and Technologies**

* Python  
* Pandas  
* NumPy  
* Jupyter Notebook  
* Microsoft Power BI  
* CSV datasets  
* Git and GitHub

## **Data Preparation**

Data preparation was performed using Python and included:

* Loading and inspecting the original datasets.  
* Cleaning column names and text responses.  
* Standardising selected demographic and employment categories.  
* Creating comparable fields across survey years where appropriate.  
* Adding a survey-year identifier.  
* Combining the cleaned datasets for analysis.  
* Checking missing values and duplicate Response IDs.  
* Preserving missing responses rather than treating them as zero.

The original survey records were retained. Invalid time-allocation values were excluded only from the affected calculations, not deleted from the source datasets.

## **Dashboard Structure**

The Power BI dashboard contains five pages:

### **1\. Remote Work Overview**

Provides an overview of survey participation, respondent characteristics and future remote-working preferences.

### **2\. Remote Work Preferences**

Examines actual remote-working arrangements and preferences by industry, location and organisation size.

### **3\. Productivity and Experience**

Explores self-reported productivity, organisational support and positive and negative employee experiences.

### **4\. Remote Work Barriers**

Highlights challenges associated with remote work, including collaboration difficulties, interruptions, connectivity and employee isolation.

### **5\. Employer Policies and Hybrid Work**

Examines policy changes, hybrid-working arrangements, workplace attendance requirements, policy satisfaction and future employer support.

## **Key Findings**

* Higher self-reported productivity increased from 52.48% in 2020 to 63.89% in 2021\.  
* The 50% remote-working category was the most common future preference in both survey years.  
* In the 2021 survey, 60.91% of respondents reported working in a hybrid arrangement.  
* 72.95% reported that their employer had updated its remote-working policy.  
* 69.51% expressed positive satisfaction with their employer's remote-working policy.  
* Difficulty collaborating with remote colleagues was the most frequently selected collaboration barrier, at 33.69%.  
* Employee isolation and motivation were among the challenges reported as worsening.

## **Recommendations**

1. **Support flexible hybrid arrangements:** Employers should consider employee preferences when designing workplace attendance and remote-working policies.  
2. **Strengthen collaboration and engagement:** Improve communication, teamwork and social connection to address isolation and collaboration difficulties.  
3. **Invest in remote-working resources:** Provide employees with suitable technology, connectivity and organisational support.

## **Limitations**

* The 2020 and 2021 surveys contain different questions and reference periods.  
* Some comparisons are descriptive and should not be interpreted as changes experienced by the same individuals.  
* Productivity measures are self-reported rather than independently measured.  
* Some questions were conditional, resulting in different valid-response denominators.  
* Missing responses and invalid time entries were handled according to the relevant analysis requirements.  
* Findings describe survey respondents and should not automatically be generalised to all employees.

## **Reproducibility**

1. Place the original survey CSV files in `data/raw/`.  
2. Set up the Python environment and install the required libraries.  
3. Run the data-cleaning script.  
4. Run the validation script.  
5. Run the export script to package the dashboard-ready CSV files.  
6. Open the Power BI project and connect it to the processed datasets.

## **Project Deliverables**

* Data preparation notebook.  
* Python preparation and validation scripts.  
* Processed survey datasets.  
* Dashboard-ready CSV files.  
* Five-page Power BI dashboard.  
* Executive summary.  
* KPI definition sheet.  
* Data quality assessment.  
* Business insights and recommendations.

## **Conclusion**

This project provides an analytical view of remote-working trends, productivity, employee experiences and employer policies across the 2020 and 2021 surveys. The findings can help organisations better understand employee needs and make informed decisions about flexible and hybrid-working arrangements.

