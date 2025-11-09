Capstone Project Peer Review

Reviewer:Parnika Nag  
Date:09-Nov-2025  

1. Unit Tests

| Aspect | Yes / No / Partial | Comments |

| API unit tests | Partial | Some endpoints have tests, but edge cases for all countries are missing. |
| Model unit tests | Yes | Model predictions are validated for expected ranges. |
| Logging unit tests | No | No automated tests found for logging. |
| Single script execution | Partial | Tests can be run together, but a few fail due to missing test data. |

2. Performance Monitoring

| Aspect | Yes / No / Partial | Comments |
|--------|-----------------|----------|
| Monitoring mechanism | Partial | Basic logging exists, but no metrics tracking or alert system. |



3. Isolation of Tests

| Aspect | Yes / No / Partial | Comments |
|--------|-----------------|----------|
| Test isolation | Partial | Unit tests write to separate folders sometimes, but some logs overwrite production files. |


4. API Functionality

| Aspect | Yes / No / Partial | Comments |
|--------|-----------------|----------|
| Predictions for specific country | Yes | Works correctly and returns expected output. |
| Predictions for all countries | Yes | Works and aggregates results as expected. |

5. Data Ingestion

| Aspect | Yes / No / Partial | Comments |
|--------|-----------------|----------|
| Automated ingestion | Yes | Function exists to read, clean, and load new data. |

6. Model Comparison

| Aspect | Yes / No / Partial | Comments |
|--------|-----------------|----------|
| Multiple models tested | Partial | Two models compared (Linear Regression and Random Forest), final choice justified. |


7. Exploratory Data Analysis (EDA)

| Aspect | Yes / No / Partial | Comments |
|--------|-----------------|----------|
| Visualizations used | Yes | Time series plots and correlation heatmaps included. |


8. Containerization

| Aspect | Yes / No / Partial | Comments |
|--------|-----------------|----------|
| Docker container | Yes | Working Docker image provided with instructions. |


9. Model vs Baseline Comparison

| Aspect | Yes / No / Partial | Comments |
|--------|-----------------|----------|
| Visualization of comparison | Yes | Plot comparing final model predictions to baseline is included. |

Additional Comments / Suggestions
- Logging unit tests should be added to ensure proper tracking.  
- Include automated performance monitoring for model drift and latency.  
- Ensure all unit tests use completely isolated test data to avoid affecting production files.  

