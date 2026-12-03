import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd


data = {
    "age": [18, 20, 22, 25, 28, 30, 32, 35],
    "salary": [25000, 30000, 35000, 42000, 50000, 55000, 62000, 70000],
    "gender": ["M", "F", "M", "F", "M", "F", "M", "F"]
}

df = pd.DataFrame(data)




#########################   RELATIONAL PLOT ################################

# PART 1: SCATTER PLOT

# Relational Plots
# │
# ├── scatterplot()        
# ├── lineplot()           



ax=sns.scatterplot( x="age",y="salary",data=df)     # this is axis level 

# yah pr size,color bi de skhte ho andr jese size="salary" size=12, aur color=""blue"    aur important hue jo apko legend bana kr deta hai hue="gender"



ax=sns.relplot(x="age",y="salary",data=df,kind="scatter")    # this is figure level    # figure level me ap relplot banate hp aur koe bi function call kr skhte ho 


# agr manually dehna ho tu de skhte ho wrna seaborn automatic labels deta hai 

ax.set_xlabel("Age of Student")                              # AXIS LEVEL PR AIS TRH USE HOTA HAI 
ax.set_ylabel("Monthly Salary")                              # AXIS LEVEL PR AIS TRH USE HOTA HAI 


ax.set_axis_labels("Age of Student", "Monthly Salary")      # FIGURE LEVEL PR AIS TRH USE HOTA HAI    # dono ho skhte hain mgr values chnge krna assignemnt varible ki 


#############################        PART 2   LINEPLOT #######################




ax=sns.lineplot(data=df,x="age",y="salary")                        # this is lineplot axis level

ax=sns.relplot(data=df,x="age",y="salary",kind="line")             # this is lineplot figure level



# agr manually dehna ho tu de skhte ho wrna seaborn automatic labels deta hai 


ax.set_xlabel("Age of Student")                              # AXIS LEVEL PR AIS TRH USE HOTA HAI 
ax.set_ylabel("Monthly Salary")                              # AXIS LEVEL PR AIS TRH USE HOTA HAI 


ax.set_axis_labels("Age of Student", "Monthly Salary")      # FIGURE LEVEL PR AIS TRH USE HOTA HAI 


ax.fig.suptitle("Age vs Salary")                            # title ais trh dete hain figure level pr 
  


plt.show()




# Bilkul, relplot() in 2 functions ko access karta hai:

# relplot()
#    │
#    ├── scatterplot()
#    └── lineplot()



###########################             CATEGORIAL PLOT            ###############################

# Categorical Plots
# ├── barplot()
# ├── countplot()
# ├── boxplot()
# ├── violinplot()
# └── stripplot() / swarmplot()




# ============================================================
# 1. BARPLOT
# ============================================================
# Gender categorical hai
# Salary numerical hai
# Har gender ki average salary show karega

x = sns.barplot(x="gender", y="salary", data=df)

x.set_xlabel("Gender")
x.set_ylabel("Average Salary")

plt.show()


# ============================================================
# 2. COUNTPLOT
# ============================================================
# Har category ki COUNT show karta hai
# Yahan Male aur Female kitne hain

x = sns.countplot(x="gender", data=df)

x.set_xlabel("Gender")
x.set_ylabel("Number of Students")

plt.show()


# ============================================================
# 3. BOXPLOT
# ============================================================
# Salary ki distribution show karta hai
# Median aur outliers bhi show karta hai
# Gender ke according salary compare kar rahe hain

x = sns.boxplot(x="gender", y="salary", data=df)

x.set_xlabel("Gender")
x.set_ylabel("Salary")

plt.show()


# ============================================================
# 4. VIOLINPLOT
# ============================================================
# Salary distribution ki shape/density show karta hai
# Gender ke according distribution compare hoti hai

x = sns.violinplot(x="gender", y="salary", data=df)

x.set_xlabel("Gender")
x.set_ylabel("Salary")

plt.show()


# ============================================================
# 5. STRIPPLOT
# ============================================================
# Har student ki individual salary ko point ki form mein show karta hai

x = sns.stripplot(x="gender", y="salary", data=df)

x.set_xlabel("Gender")
x.set_ylabel("Salary")

plt.show()


# ============================================================
# 6. SWARMPLOT
# ============================================================
# Individual salary points show karta hai
# Points ko intelligently spread karta hai
# Taake overlap kam ho

x = sns.swarmplot(x="gender", y="salary", data=df)

x.set_xlabel("Gender")
x.set_ylabel("Salary")

plt.show()






####################################   DISTRIBUTION PLOT  #######################################
# DISTRIBUTION PLOTS

# Histplot → numerical data ki distribution
sns.histplot(data=df, x="salary")

# KDE Plot → smooth distribution curve
sns.kdeplot(data=df, x="salary")

# ECDF Plot → cumulative distribution
sns.ecdfplot(data=df, x="salary")




##################################    MATRIX PLOT       ####################################

# MATRIX PLOTS

# Heatmap → values ko colors ki matrix mein show karta hai
sns.heatmap(df[["age", "salary"]].corr(), annot=True)

# Pairplot → multiple numerical variables ke relationships
sns.pairplot(df)

# Jointplot → 2 variables ka relationship + distributions
sns.jointplot(data=df, x="age", y="salary")






# Plot Type	Color ke liye
# 🔵 Relational	                        color=
# 🟣 Categorical	                    color=
# 🟢 Distribution                   	color=
# 🔥 Matrix / Heatmap                  	cmap=