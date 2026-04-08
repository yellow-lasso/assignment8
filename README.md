# Congressional Trade Disclosure Analysis Tool (Web Prototype – Assignment 8)

## Overview

This project continues the development of the Congressional Trade Disclosure Analysis Tool by transitioning user input from a command-line interface (CLI) to a web-based interface using Flask.

In this version, users can submit trade data through an HTML form rendered in a web browser. The submitted data is processed by the Flask application, structured into a dictionary, and saved to a persistent JSON file. This marks the first step in building a fully interactive web application.

---

## Features

The application provides the following functionality:

### 1. Web-Based Input Form

- A Flask route (`/add`) displays an HTML form.
- The form allows users to enter all required trade fields:
  - Representative name
  - Trade date
  - Disclosure date
  - Ticker symbol
  - Asset type
  - Transaction type
  - Amount minimum
  - Amount maximum
  - Source

---

### 2. Form Submission (POST Request)

- When the form is submitted, a POST request is sent to the Flask application.
- The application extracts the form data using `request.form`.
- The data is structured into a Python dictionary.

---

### 3. Data Persistence

- The submitted trade is added to the existing dataset.
- The updated dataset is saved to `data.json`.
- Data is stored in a structured, human-readable JSON format.

---

### 4. Redirect After Submission

- After successfully saving a trade, the application redirects the user back to the home page.
- This prevents duplicate form submissions and improves user experience.

---

## Project Structure
