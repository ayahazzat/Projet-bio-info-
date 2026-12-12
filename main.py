
import math
import matplotlib.pyplot as plt


# 1. Create the CSV file for Colon
def create_colon_csv(input_path, output_path):

    input_file = open(input_path, 'r')
    output_file = open(output_path, 'w')

    input_file.readline()
    output_file.write('mouse_ID;treatment;experimental_day;counts_live_bacteria_per_wet_g\n')

    for line in input_file:
        columns = line.replace('\n', '').split(';')

        if columns[8] == 'Colon':
            output_file.write(columns[1] + ';' + columns[2] + ';' +
                              columns[5] + ';' + columns[9] + '\n')

    input_file.close()
    output_file.close()


# 2. Create the CSV files for Ileum and Caecum
def create_organ_csv(input_path, output_path, organ_name):

    input_file = open(input_path, 'r')
    output_file = open(output_path, 'w')

    input_file.readline()
    output_file.write('treatment;counts_live_bacteria_per_wet_g\n')

    for line in input_file:
        columns = line.replace('\n', '').split(';')

        if columns[8] == organ_name and columns[6] == '21':
            output_file.write(columns[2] + ';' + columns[9] + '\n')

    input_file.close()
    output_file.close()


# 3. Create the boxplots
def plot_organ_boxplot(csv_path, image_path, organ_title):

    data_file = open(csv_path, 'r')
    data_file.readline()

    antibiotic_list = []
    placebo_list = []

    for line in data_file:
        columns = line.replace('\n', '').split(';')
# Convert bacterial counts into log10 values
        value = math.log10(float(columns[1]))
# Separate the data according to the treatment
        if columns[0] == 'Antibiotic':
            antibiotic_list.append(value)
        elif columns[0] == 'Placebo':
            placebo_list.append(value)

    data_file.close()

    fig, ax = plt.subplots()
# Create one boxplot for each treatment

    box = ax.boxplot([placebo_list, antibiotic_list],
                     positions=[1, 2], tick_labels=['', ''],
                     patch_artist=True, showfliers=False)

    colors = ['blue', 'red']

    for i in range(2):
        box['boxes'][i].set_facecolor(colors[i])
        box['boxes'][i].set_edgecolor(colors[i])
        box['boxes'][i].set_alpha(0.25)
        box['medians'][i].set_color('grey')

    for item in box['whiskers'] + box['caps']:
        item.set_color('grey')

    # Add individual points
    shift_list = [-0.03, 0.02, -0.01, 0.03, -0.02,
                  0.01, 0.0, -0.04, 0.04, -0.02]

    x_placebo = []
    for i in range(len(placebo_list)):
        x_placebo.append(1 + shift_list[i % len(shift_list)])

    x_abx = []
    for i in range(len(antibiotic_list)):
        x_abx.append(2 + shift_list[i % len(shift_list)])

    ax.scatter(x_abx, antibiotic_list, color='red',
               alpha=0.25, label='ABX')
    ax.scatter(x_placebo, placebo_list, color='blue',
               alpha=0.25, label='Placebo')

    ax.set_title(organ_title)
    ax.set_ylabel('log10(live bacteria/wet g)')
    ax.set_xlabel('Treatment')
    ax.grid(True, linestyle='--', color='grey')
    ax.legend(loc='center right')

    plt.savefig(image_path)
    plt.close()


# 4. Create the fecal bacteria graph
def plot_fecal_area(csv_path, image_path):

    data_file = open(csv_path, 'r')
    data_file.readline()

    all_treatments = []
    all_days = []
    all_values = []
    unique_days = []

    for line in data_file:
        columns = line.replace('\n', '').split(';')

        treatment = columns[1]
        day = int(columns[2])
        value = math.log10(float(columns[3]))

        all_treatments.append(treatment)
        all_days.append(day)
        all_values.append(value)

        if day not in unique_days:
            unique_days.append(day)

    data_file.close()
    unique_days.sort()

    abx_min = []
    abx_max = []
    abx_mean = []
    pla_min = []
    pla_max = []
    pla_mean = []
# Calculate the minimum, maximum and mean for each day
    for day in unique_days:
        abx_today = []
        pla_today = []

        for i in range(len(all_days)):
            if all_days[i] == day:
                if all_treatments[i] == 'Antibiotic':
                    abx_today.append(all_values[i])
                elif all_treatments[i] == 'Placebo':
                    pla_today.append(all_values[i])

        abx_min.append(min(abx_today))
        abx_max.append(max(abx_today))
        abx_mean.append(sum(abx_today) / len(abx_today))

        pla_min.append(min(pla_today))
        pla_max.append(max(pla_today))
        pla_mean.append(sum(pla_today) / len(pla_today))

    fig, ax = plt.subplots()
    # Display the shaded area between minimum and maximum values
    # Antibiotic
    ax.fill_between(unique_days, abx_min, abx_max, color='red', alpha=0.2)
    ax.plot(unique_days, abx_min, color='red', alpha=0.3)
    ax.plot(unique_days, abx_max, color='red', alpha=0.3)
    ax.plot(unique_days, abx_mean, color='grey',
            linestyle='--', linewidth=0.8, label='Antibiotic')

    # Placebo
    ax.fill_between(unique_days, pla_min, pla_max,  color='blue', alpha=0.2)
    ax.plot(unique_days, pla_min, color='blue', alpha=0.3)
    ax.plot(unique_days, pla_max, color='blue', alpha=0.3)
    ax.plot(unique_days, pla_mean, color='grey',
            linestyle='--', linewidth=0.8, label='Placebo')

    ax.set_title('Fecal live bacteria')
    ax.set_xlabel('Washout day')
    ax.set_ylabel('log10(live bacteria/wet g)')
    ax.grid(True, linestyle='--', color='grey')
    ax.legend(loc='center right')
    plt.savefig(image_path)
    plt.close()


# MAIN PROGRAM
input_csv_path = 'input/data_real-2.csv'

create_colon_csv(input_csv_path, 'output/colon_data.csv')
create_organ_csv(input_csv_path, 'output/ileum_data.csv', 'Ileum')
create_organ_csv(input_csv_path, 'output/caecum_data.csv', 'Caecum')

plot_organ_boxplot('output/ileum_data.csv',
                   'images/ileum_boxplot.png', 'Ileal live bacteria')

plot_organ_boxplot('output/caecum_data.csv',
                   'images/caecum_boxplot.png', 'Cecal live bacteria')

plot_fecal_area('output/colon_data.csv', 'images/fecal_bacteria.png')

print("All CSV files and images have been successfully created!")
