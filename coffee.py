#!/usr/bin/python2

import gspread

def getLastRoasts(gcloud_api_json, num_of_roasts = 5):
    last_roasts = list()
    google_cloud = gspread.service_account(gcloud_api_json)
    coffee_roasts = google_cloud.open('coffee_roasts')
    columns = ['date', 'bean', 'coo', 'process']
    for row in range(2, 2 + num_of_roasts):
        values = dict(zip(columns, coffee_roasts.sheet1.row_values(row)))
        last_roasts.append(values)
    last_roasts.reverse()
    return last_roasts
