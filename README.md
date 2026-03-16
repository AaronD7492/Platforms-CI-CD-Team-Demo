# Enterprise CI/CD Demo

This repository contains a small Python-based demo application used to demonstrate a basic CI/CD pipeline for an enterprise applications development project.

## Demo Purpose

The pipeline demonstrates:

- linting
- unit testing
- integration testing
- acceptance testing
- performance smoke testing
- artifact packaging
- mock deployment

## Demo Business Context

The example application simulates a very small part of an enterprise order workflow:

- validating subscriber orders
- checking inventory
- allocating stock
- returning accepted or rejected order responses

## Run locally

Install dependencies:

```bash
pip install -r requirements.txt