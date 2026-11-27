# google play store data analysis

a small data analysis project exploring the google play store dataset using python.

## about the project

i wanted to get some practical experience working with real-world data and understand how data analysis works outside of just following tutorials.

for this project, i used a dataset containing information about google play store applications to explore a few questions about app ratings, pricing, size and popularity.

this was also an opportunity to get more comfortable with pandas, numpy and matplotlib.

## questions explored

the project looks at four main questions:

1. which app categories have the highest average ratings?
2. do paid apps receive better ratings than free apps?
3. is there a relationship between app size and user ratings?
4. which app categories have the highest number of installs?

## tools and libraries

- python
- pandas – data cleaning and manipulation
- numpy – numerical operations and correlation
- matplotlib – data visualisation

## what i did

- loaded and inspected the dataset using pandas
- handled missing ratings and invalid values
- cleaned install numbers and prices so they could be analysed numerically
- converted app sizes from KB and MB into a common unit
- grouped applications by category and type
- calculated average ratings and total installs
- created bar charts and scatter plots to understand the results
- calculated the correlation between app size and ratings

## some initial findings

- events and education appeared among the higher-rated categories in my initial analysis.
- paid apps had a slightly higher average rating than free apps, although the difference was small.
- the correlation between app size and ratings was approximately 0.004 in my initial analysis, suggesting almost no linear relationship.
- games and communication accounted for a particularly large share of installs.

these are observations from the initial analysis and may change depending on the cleaning and filtering applied.

## project structure

```text
google-play-store-analysis/
│
├── googleplaystore.csv
├── analysis.py
├── README.md
└── requirements.txt
```

## running the project

clone the repository:

```bash
git clone YOUR_REPOSITORY_LINK
```

install the required libraries:

```bash
pip install -r requirements.txt
```

run the script:

```bash
python analysis.py
```

## what i learned

this project helped me understand the basics of working with datasets, particularly data cleaning, grouping, aggregation and visualisation.

i also got a better understanding of how missing data can affect results and why correlation should be interpreted carefully.

## a note on development

this is one of my first independent data analysis projects. i used AI tools occasionally to help understand certain pandas operations, troubleshoot errors and improve parts of the code.

i still worked through the analysis myself and am using the project as a way to build a better understanding of the underlying concepts.

more projects to come.