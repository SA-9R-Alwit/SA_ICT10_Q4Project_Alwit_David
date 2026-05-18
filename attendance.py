from pyscript import document, display, when
import numpy as np
import matplotlib.pyplot as plt

@when("click", "#submit-btn")
def generate_graph(event):
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
    absences = []

    for day in days:
        val = document.getElementById(day.lower()).value
        absences.append(int(val) if val else 0)

    absence_array = np.array(absences)


    plt.close('all')

    fig, ax = plt.subplots(figsize=(7,4))
    
 
    bar_colors = ["#A3C6E2", "#7EACCB", "#5992B5", "#3A7397", "#215374"]
    
    ax.bar(days, absence_array, color=bar_colors)

    ax.set_title("Weekly Attendance: Number of Absences")
    ax.set_xlabel("Days of the Week")
    ax.set_ylabel("Total Absences")


    max_y = np.max(absence_array)
    ax.set_ylim(0, max_y + 5)

    plot_div = document.getElementById("plot")
    plot_div.innerHTML = ""
    
    display(fig, target="plot")


    fig, ax = plt.subplots(figsize=(7,4))
    
    
    fig.patch.set_facecolor('#0b192c')  
    ax.set_facecolor('#1e3e62')         
    
    ax.title.set_color('#ffffff')
    ax.xaxis.label.set_color('#ffffff')
    ax.yaxis.label.set_color('#ffffff')
    ax.tick_params(colors='#ffffff')
  