# About CareCast

**CareCast — Hospital Patient Arrival Prediction System Using Poisson Distribution**

## Overview
CareCast is an educational web application designed to demonstrate how probability and statistical modelling can support hospital patient-arrival estimation. It uses the Poisson distribution to calculate the probability of observing an exact number of arrivals during a fixed time interval.

## Problem statement
Hospitals need to prepare staff, beds and other resources for changing patient demand. Estimating arrivals can support planning, but manual estimation may not clearly communicate uncertainty.

## Objectives
1. Apply the Poisson distribution to a practical healthcare-related example.
2. Calculate the probability of an exact patient-arrival count.
3. Present results in a simple and understandable interface.
4. Maintain a history of calculations for review.
5. Demonstrate frontend and backend integration.

## Scope
The application accepts an average arrival rate (λ), a target patient count (x), and a time interval. It returns the exact-count probability, expected arrivals and standard deviation. The current version is a learning prototype and does not connect to hospital systems or real patient records.

## Formula
P(X = x) = (e^(-λ) × λ^x) / x!

## Future enhancements
- Visual charts for probability distributions.
- Date- and time-based arrival trends.
- CSV export for prediction history.
- Authentication and role-based access.
- Integration with validated, anonymized historical arrival data.
