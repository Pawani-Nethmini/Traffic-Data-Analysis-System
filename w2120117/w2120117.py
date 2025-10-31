#Author:M.H.A.P.Nethmini Hettiarachchi
#Date:30/11/2024
#Student ID:20240167
#Westminster Username:w2120117

import tkinter as tk
import csv


# Task A: Input Validation
def validate_date_input():
    while True:
        try:
            #Prompt for year
            year=int(input("Please enter the year of the survey in the format YYYY:"))
            if not year:
                print("Empty input: Please try again")
                continue

            year=int(year)
            if 2000<=year<=2024:
                if (year%4==0 and year%100!=0 or year%400==0):   #check year leap or not
                    Leap_year_checking=True
                    break
                else:
                    Leap_year_checking=False
                    break
            else:
                print("Out of range-values must be in the range on 2000 and 2024.")
                continue
        except ValueError:
            print("Integer required-please enter a valid number.")
    while True:
        try:
            #Prompt for month
            month=int(input("Please enter the month of the survey in the format MM:"))
            if not month:
                print("Empty input: Please try again")
                continue

            month=int(month)
            if 1<=month<=12:
                break
            else:
                print("Out of range-values must be in the range on 1 and 12.")
                continue
        except ValueError:
            print("Integer required-please enter a valid number.")
    while True:
        try:
            #Prompt for day
            day=int(input("Please enter the day of the survey in the format DD:"))
            if not day:
                print("Empty input: Please try again")
                continue
            End_in_31=[1,3,5,7,8,10,12]
            End_in_30=[4,6,9,11]

            day=int(day)
            if month in End_in_31:
                if 1<=day<=31:
                    break
                else:
                    print("Out of range-values must be in the range 1 and 31.")
                    continue
            elif month in End_in_30:
                if 1<=day<=31:
                    break
                else:
                    print("Out of range-values must be in the range 1 and 31.")
            else:
                if (Leap_year_checking==True):
                    if 1<=day<=29:
                        break
                    else:
                        print("Out of range-values must be in the range 1 and 29.")
                else:
                    if 1<=day<=28:
                        break
                    else:
                        print("Out of range-values must be in the range 1 and 28.")
        except ValueError:
            print("Integer required-please enter a valid number.")

    #converts the day and month to two digits
    File_Name=f"traffic_data{day:02}{month:02}{year}.csv"
    return File_Name


def validate_continue_input():
    #Prompts the user to decide whether to load another dataset
    while True:
        runagain=input("Enter 'Y' to load new dataset or 'N' to quit").strip().upper() #removes unnecessary spaces and caplitalizes the user input
        if runagain=='Y' or runagain=='N':
            return runagain
        else:
            continue
    

# Task B: Processed Outcomes
def process_csv_data(file_path):
    
    total_vehicles=total_trucks=total_electricVehicles=two_wheeled=bus_north=forward=bicycles=speedlimit=Elm_Rabbit=Hanley_Westway=scooter=max_count=peakhour_vehicles=peak_hours=hours_of_rain=peak_count=0
    hourly_vehicles={}
    peak_times =[]
    hour_counts ={}

    try:
        with open(file_path, 'r') as file:
            next(file)
            lines=file.readlines()

            for line in lines:
                columns=line.strip().split(",")
                #Count each row determine the total number of vehicles
                total_vehicles+=1
                
                #Get total number of trucks
                if columns[8]=="Truck":
                    total_trucks+=1

                #Get total number of electric vehicles
                if columns[9]=="True":
                    total_electricVehicles+=1

                #Get total number of two-wheeled vehicles
                if columns[8].strip()=="Scooter" or columns[8].strip()=="Bicycle" or columns[8].strip()=="Motorcycle":
                    two_wheeled+=1

                #Buses leaving Elm Avenue/Rabbit Road junction heading north
                if columns[8]=="Buss" and columns[4]=="N" and columns[0]=="Elm Avenue/Rabbit Road":
                    bus_north+=1
                    
                #Total number of vehicles passing through both junctions without turning left or right
                if columns[3]==columns[4]:
                    forward+=1

                #Percentage of trucks
                truck_percentage=round((total_trucks/total_vehicles)*100)

                #Average number of bicycles per hour
                if columns[8]=="Bicycle":
                    bicycles+=1
                bicycle_average=round(bicycles/24)

                #Total number of vehicles recorded as over the speed limit
                if int(columns[7])>int(columns[6]):
                    speedlimit+=1

                #Total number of vehicles recorded through only Elm Avenue/Rabbit Road junction
                if columns[0]=="Elm Avenue/Rabbit Road":
                    Elm_Rabbit+=1

                #Total number of vehicles recorded through only Hanley Highway/Westway junction
                if columns[0]=="Hanley Highway/Westway":
                    Hanley_Westway+=1

                #percentage of vehicles through Elm Avenue/Rabbit Road that are Scooters
                if columns[8]=="Scooter" and columns[0]=="Elm Avenue/Rabbit Road":
                    scooter+=1
                scooter_percentage = round((scooter/Elm_Rabbit)*100)

                #Number of vehicles recorded in the peak hour on Hanley Highway/Westway
                for row in file:
                    if columns[0]=="Hanley Highway/Westway":
                        hour=int(columns[2].split(":")[0])
                        if hour in hourly_vehicles:
                            hourly_vehicles[hour]+=1   #adds one to that specific key
                        else: #if the certain key in not in the dict.
                            hourly_vehicles[hour]=1    #assigns one to that key

                        if hourly_vehicles:
                            for hour in hourly_vehicles:
                                max_count=max(max_count, hourly_vehicles[hour])
                                peakhour_vehicles=max_count
                        else:
                            peakhour_vehicles=0
                            
                #Time or times of the peak traffic hour on Hanley Highway/Westway  
                if columns[0].strip()=="Hanley Highway/Westway":
                    hour=columns[2][:2]
                    hourly_vehicles[hour]=hourly_vehicles.get(hour, 0)+1

                    if hourly_vehicles[hour]>peakhour_vehicles:
                        peakhour_vehicles = hourly_vehicles[hour]
                        peak_times = [f"Between {hour}:00 and {int(hour)+1}:00"]
                    elif hourly_vehicles[hour] == peakhour_vehicles:
                        peak_times.append(f"Between {hour}:00 and {int(hour)+1}:00")

                    peak_times_string = ", ".join(peak_times) #This gives the output without square brackets by jining all elements of peak_times into a single string, separated by a comma and space
                    

            #Total hours of rain
            rain=set()
            for line in lines:
                columns=line.strip().split(",")
                if columns[5].strip().lower()=="light rain" or columns[5].strip().lower()=="heavy rain":
                    rain.add(columns[2][:2])
            hours_of_rain = len(rain) # this will give the len of the set names 'rain' without counting the duplicated values

            outcomes =  [f'Data file selected:{file_path}',
                     f'The total number of vehicles recorded for this date is {total_vehicles}',
                     f'The total number of trucks recorded for this date is {total_trucks}',
                     f'The total number of electric vehicles recorded for this date is {total_electricVehicles}',
                     f'The total number of two-wheeled vehicles recorded for this date is {two_wheeled}',
                     f'The total number of buses leaving Elm Avenue/Rabbit Road heading worth is {bus_north}',
                     f'The total number of vehicles through both junctions not turning left or right is {forward}',
                     f'The percentage of total vehicles recorded that are trucks for this date is {truck_percentage}%',
                     f'The average number of bicycles per hour for this date is {bicycle_average}',
                     '',
                     f'The total number of vehicles recorded as over the speed limit for this date is {speedlimit}',
                     f'The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is {Elm_Rabbit}',
                     f'The total number of vehicles recorded through Hanley Highway/Westway junction is {Hanley_Westway}',
                     f'{scooter_percentage}% of the vehicles recorded through Elm Avenue/Rabbit Road are scooters',
                     '',
                     f'The most vehicles through Hanley Highway/westway were recorded in {peakhour_vehicles}',
                     f'The highest number of vehicles in an hour on Hanley Highway/Westway is {peak_times_string}',
                     f'The number of rain for this date is {hours_of_rain}']
            
            Histograme_data = {'Elm Avenue/Rabbit Road': [0]*24,'Hanley Highway/Westway': [0]*24}

            with open(file_path, 'r') as DataFile:
                reader = csv.DictReader(DataFile)
                for row in reader:
                    junction_name = row.get("JunctionName", "").lower()
                    time_of_day = row.get("timeOfDay", "")

                    if time_of_day:
                        hour = int(time_of_day.split(":")[0])
                    else:
                        hour=0

                    if "hanley highway/westway" in junction_name:
                        Histograme_data["Hanley Highway/Westway"][hour] += 1
                    if "elm avenue/rabbit road" in junction_name:
                        Histograme_data["Elm Avenue/Rabbit Road"][hour] += 1

            return outcomes,Histograme_data
            
        
    #If file is not in the given location
    except FileNotFoundError:
        print("File not found")
        #return[]
        
def display_outcomes(outcomes):
    """
    Displays the calculated outcomes in a clear and formatted way.
    """
    for Outcome_row in outcomes:
        print(Outcome_row)

    

# Task C: Save Results to Text File
def save_results_to_file(outcomes,file_path, file_name="results.txt"):

    with open(file_name, 'a') as file:
        
        for printer in outcomes:
            file.write(f"{printer}\n")
        file.write("\n*************************\n")


# Task D: Histogram Display


class HistogramApp:
    def __init__(self, traffic_data, date):
        self.traffic_data=traffic_data
        self.date=date
        self.root=tk.Tk()
        self.canvas = None  # Will hold the canvas for drawing

    def setup_window(self):
        self.root.title("Histogram of vehicle frequency per hour")
        self.width=1000
        self.height=600
        self.root.resizable(False, False)
        self.canvas=tk.Canvas(self.root, width=self.width, height=self.height, bg="white")
        self.canvas.pack()

        self.canvas.create_text(
            305, 20, text=f"Histogram of Vehicles Frequency per Hour ( {self.date[12:14]}/{self.date[14:16]}/{self.date[16:20]} )",
            font=("Arial", 16), fill="black"
        )

    def draw_axes(self):
        #Define margins and scaling factors
        margin=50
        bar_width=15
        max_height=self.height-2*margin
        
        self.canvas.create_line(margin, self.height-margin, self.width-50, self.height-margin, fill="black", width=2)
        self.canvas.create_text(self.width/2, self.height-10, text="Hours 00:00 to 24:00", font=("Arial",10))
        for i in range(24):
            x=65 + i * 38
            self.canvas.create_text(x, self.height-40, text=f"{i:02}", font=("Arial",10))
 
    
    def draw_histogram(self):
        #Draw lables and bars
        junctions=list(self.traffic_data.keys())

        hhw=self.traffic_data["Hanley Highway/Westway"]
        elm=self.traffic_data["Elm Avenue/Rabbit Road"]

        hhw_max = max(hhw)
        elm_max = max(elm)
        graph_scale=max(hhw_max,elm_max)

        max_height = 350          #Maximum bar height for scaling
        bar_width=15              #Width of each bar
        margin=50
        colors=["green","red"]    #Colors for junctions

        for hour in range(24):
            base_x=50 + hour * 38 #Base x position

        #Draw bars for each junctions and hour
            for i, junction in list(enumerate(junctions)):
                value=self.traffic_data[junction][hour]              #Traffic data for this junction and hour 
                bar_height=int((value / graph_scale) * max_height)   #Scale the height
                x1=base_x + i * bar_width
                x2=x1 + bar_width
                y1=self.height - margin - bar_height
                y2=self.height - margin

            #Draw the bar   
                self.canvas.create_rectangle(x1,y1,x2,y2,fill=colors[i],outline="black")
            #add data lables
                self.canvas.create_text(x1 + 8, y1 - 8, text=f"{value:02}", font=("Arial", 8), fill=colors[i])
          
    
    def add_legend(self):
        self.canvas.create_rectangle(50, 70, 70, 90, fill="green", outline="black")
        self.canvas.create_text(90, 80, text="Elm Avenue/Rabbit Road", anchor="w", font=("Arial", 10))

        self.canvas.create_rectangle(50, 100, 70, 120, fill="red", outline="black")
        self.canvas.create_text(90, 110, text="Hanley Highway/Westway", anchor="w", font=("Arial", 10))

    def run(self):
        self.setup_window()
        self.draw_axes()
        self.draw_histogram()
        self.add_legend()
        self.root.mainloop()


# Task E: Code Loops to Handle Multiple CSV Files
class MultiCSVProcessor:
    def __init__(self):
        """
        Initializes the application for processing multiple CSV files.
        """
        self.outcomes=None

    def load_csv_file(self, file_path):
        
        self.outcomes, self.traffic_data=process_csv_data(file_path)
        

    def clear_previous_data(self):
        """
        Clears data from the previous run to process a new dataset.
        """
        self.outcomes=None
        self.traffic_data=None

    def handle_user_interaction(self):
        #Get the csv file and ask user if they want to process another file
        while True:
            File_Name=validate_date_input()
            self.load_csv_file(File_Name)

            if self.outcomes:
                display_outcomes(self.outcomes)

                histogram_app=HistogramApp(self.traffic_data, File_Name)
                histogram_app.run()

            save_results_to_file(self.outcomes,File_Name)
            
            choice=validate_continue_input()
            if choice == "Y":
                continue
            elif choice == "N":
                print("Program Ended, Goodbye!")
                break
            

    def process_files(self):
        self.handle_user_interaction()

if __name__ == "__main__":
    Exicute = MultiCSVProcessor()
    Exicute.process_files()




