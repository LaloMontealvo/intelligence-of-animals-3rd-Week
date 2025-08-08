Intelligence of Pets – Data Wrangling Project

Introduction
In this project, we explore the relationship between dog breed intelligence and obedience levels. Our hypothesis is:

"Do the top 10 most intelligent dog breeds also have the highest obedience rates?"

The goal was to use real-world data, apply data wrangling techniques, and produce meaningful insights about trainability, intelligence, and breed traits.

Data Used
Source 1 – Existing Dataset
AKC Breed Traits CSV
Includes 100+ breeds with multiple behavioral, physical, and personality traits.
Source 2 – Custom Intelligence Ranking
A manually created CSV (dog_intelligence.csv) that ranked the top 10 breeds based on published obedience research.
Source 3 – API (optional enhancement)
API Ninjas – Dogs API used to enrich data with descriptions or additional behavioral traits.
Challenges:

Mismatch in breed names between sources
Handling missing values and structural differences
Limited structured intelligence data publicly available
Questions We Asked
1. Do the top 10 most intelligent dog breeds also rank high in obedience?
Yes — nearly all top intelligence-ranked breeds showed obedience rates over 90%.

2. Are high intelligence breeds also more energetic?
Partially — some highly intelligent dogs (e.g., Border Collie) have high energy, while others (like Papillon) do not.

3. Are there outliers — breeds that are obedient but not "intelligent"?
A few breeds scored well on obedience but were not in the Top 10 intelligence list, suggesting possible bias in original intelligence rankings.

Methodology
Data Wrangling & Cleaning
We applied the following cleaning techniques:

.dropna() to handle missing data
.str.lower() and .str.replace() for consistent naming
Mapped breed names to intelligence ranks with .map() and .str.contains()
Removed duplicates and irrelevant columns
Structuring & Combining
Created new column: Intelligence_Rank
Merged intelligence data with AKC dataset using Breed as key
Aggregated metrics like obedience rate and energy level
Analysis & Visualization
Plotted obedience vs intelligence using bar plots and correlation matrices
Analyzed trends and filtered for Top 10 intelligent breeds
Applied groupby + aggregation to draw insights
Conclusions
The hypothesis is supported: Top 10 most intelligent breeds consistently scored high in obedience.
A strong correlation was observed between trainability and intelligence.
This information can be useful for:
Dog adopters looking for easy-to-train breeds
Trainers and behaviorists creating custom training programs
Further Questions
Could intelligence rankings be culturally biased?
Would training success vary by owner experience?
How does energy level interact with obedience in different home environments?
Code Quality & Best Practices
Created modular code with reusable functions
Followed naming conventions (snake_case)
Cleaned unused imports and variables
All data cleaning steps placed in functions (cleaning.py recommended)
Documented code using comments and markdown
Project Links
## Project Links

- [GitHub Repository: Intelligence-of-animals-Week-3](https://github.com/LaloMontealvo/intelligence-of-animals-3rd-Week)
- [Presentation Slides: Google Slides](https://docs.google.com/presentation/d/10P34fBlDQMmygxaCFCXsomlgvNDugtI07IkE18zRj-0/edit?usp=sharing)

## 📊 Data Sources

- [AKC Breed Info.csv](https://github.com/LaloMontealvo/Intelligence-of-animals-Week-3/blob/main/AKC%20Breed%20Info.csv)
- [Dog Breed Characteristics.csv](https://github.com/LaloMontealvo/Intelligence-of-animals-Week-3/blob/main/dog_breed_characteristics.csv)
- [Dog Intelligence.csv](https://github.com/LaloMontealvo/Intelligence-of-animals-Week-3/blob/main/dog_intelligence.csv)
- [Dogs Ranking Dataset.csv](https://github.com/LaloMontealvo/Intelligence-of-animals-Week-3/blob/main/dogs-ranking-dataset.csv)