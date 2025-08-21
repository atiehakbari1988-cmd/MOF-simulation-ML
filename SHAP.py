# %%
import numpy as np
import pandas as pd
from sklearn import linear_model
from matplotlib import pyplot as plt
import seaborn as sns
from scipy import stats

SEED = 42

# %%
def remove_outliers(df):
    z_scores = np.abs(stats.zscore(df))
    return df[(z_scores < 3).all(axis=1)]

def normalize(df):
    mean = df.mean()
    std = df.std()
    return (df - mean) / std

uptake = pd.read_csv("result.csv", index_col=0)
uptake.shape
uptake.head
#uptake = remove_outliers(uptake)
#y_std = uptake['loading(mgr/gr)'].std()
#/y_mean = uptake['loading(mgr/gr)'].mean()

# %%
from sklearn.preprocessing import PolynomialFeatures

X = uptake[['Qst(kJ/mol)'
            ,'PLD'
            ,'pore volume(cm3/gr)'
            ,'ASA(m2/cm3)'
            ,'AV(cm3/gr)'
            ,'KH(mol/Kg*Pa)']]

X['pore volume(cm3/gr)_exponent'] = 0.04**(X['pore volume(cm3/gr)'])
y = uptake['5-FU loading(gr/gr)']

#poly = PolynomialFeatures(degree=2)
#X_poly = poly.fit_transform(X)

#X = 0.04**(X['cm3_g'])
#y = y_log

print(X.shape)
print(y.shape)
#X.head
#y.head
X.describe()

# %%
print(X[(X['ASA(m2/cm3)'] > 2) & (y < 2100)].index)

# %%
import matplotlib.pyplot as plt

columns = ['Qst(kJ/mol)', 'PLD', 'pore volume(cm3/gr)', 'pore volume(cm3/gr)_exponent', 'ASA(m2/cm3)', 'KH(mol/Kg*Pa)']
viz = X[columns]

viz.hist()
plt.show()


# %% [markdown]
# ## Drawing every X Dimension by y Dimension scatter plot of the data.

# %%
import matplotlib as mpl
import seaborn as sns  

sns.set_theme(style="ticks", font_scale=1.25,)
norm = plt.Normalize(vmin=0,vmax=6)
cmap= sns.color_palette('jet_r', as_cmap= True)
sm = plt.cm.ScalarMappable(cmap= cmap, norm=mpl.colors.Normalize())
g = sns.scatterplot( 
   data = uptake, 
   x = "ASA(m2/cm3)", y = "5-FU loading(gr/gr)", hue= "AV(cm3/gr)" , size="PLD" , sizes=(2,200)
   , palette= cmap
   , edgecolor='gray'
   , alpha=0.5
   , legend= False
   ,hue_norm=sm.norm
    ) 
cbar = plt.colorbar(sm, ax = plt.gca())
cbar.set_label('AV(cm3/gr)')
plt.savefig("ASA.eps",format='eps')
plt.show()

# %%
import matplotlib as mpl
import seaborn as sns  

sns.set_theme(style="ticks", font_scale=1.25)
norm = plt.Normalize(vmin=0,vmax=6)
cmap= sns.color_palette('jet_r', as_cmap= True)
sm = plt.cm.ScalarMappable(cmap= cmap, norm=mpl.colors.Normalize())
g = sns.scatterplot( 
   data = uptake, 
   x = "Qst(kJ/mol)", y = "AV(cm3/gr)", hue= "Qst(kJ/mol)" , size="ASA(m2/cm3)" , sizes=(2,200)
   , palette= cmap
   , edgecolor='gray'
   , alpha=0.5
   , legend= False
   ,hue_norm=sm.norm
    ) 
cbar = plt.colorbar(sm, ax = plt.gca())
cbar.set_label('AV(cm3/gr)')
plt.savefig("qst.png")
plt.show()

# %%
#for dim_name in X.columns:
    tmp = X[dim_name]

    plt.scatter(tmp, y, s = 10, marker='.', color="blue")
    plt.title(dim_name)
    # mng = plt.get_current_fig_manager()
    # mng.window.state('zoomed')
    plt.xlabel(dim_name)
    plt.ylabel(y.name)
    plt.show()

# %%
#import matplotlib.pyplot as plt

#fig, axes = plt.subplots(nrows=len(X.columns), figsize=(4, 20))  # Create a figure with multiple subplots

#for ax, dim_name in zip(axes, X.columns):
    tmp = X[dim_name]

    ax.scatter(tmp, y, s=10, marker='.', color="blue")
    #ax.set_title(dim_name)
    ax.set_xlabel(dim_name)
    ax.set_ylabel(y.name)

    # Optionally maximize the figure window:
    #mng = plt.get_current_fig_manager()
    #mng.window.state('zoomed')

#plt.tight_layout()  # Adjust layout for better spacing
plt.subplots_adjust(hspace=0.3)  # Set horizontal and vertical spacing
plt.show()


# %%
import matplotlib.pyplot as plt

#fig, axs = plt.subplots(nrows=int(len(X.columns)/2), ncols=2, sharex='none', sharey='row', figsize=(15, 15))  # Create a figure with multiple subplots
#i, j = axs.shape
#print('i=' , i, 'j=',j)
xcolms = 0
for ix in range (i):
    for jx in range (j):
        
        print(ix,jx , xcolms)
        tmp = X.iloc[:,xcolms]
        dim_name = X.columns[xcolms]
        print(dim_name)
        axs[ix,jx].scatter(tmp, y, s=10, marker='.', color="blue")
        #ax.set_title(dim_name)
        axs[ix,jx].set(xlabel = dim_name)
        xcolms +=1 
        if xcolms % 2 != 0 : 
              axs[ix,jx].set(ylabel=y.name)

    # Optionally maximize the figure window:
    #mng = plt.get_current_fig_manager()
    #mng.window.state('zoomed')

#plt.tight_layout()  # Adjust layout for better spacing

#plt.subplots_adjust(hspace=0.3)  # Set horizontal and vertical spacing
#plt.show()


# %%
#plt.figure(figsize=(10, 8))
#corr1 = X.corr(method='pearson')
#heatmap = sns.heatmap(corr1, annot=True, cmap = "coolwarm")
#heatmap.set_title('Correlation Heatmap', fontdict={'fontsize':12}, pad=8);
#plt.show()

# %%
#plt.figure(figsize=(10, 8))
#heatmap = sns.clustermap(corr1, annot=True, cmap = "plasma")

# %%
from sklearn.model_selection import train_test_split, cross_val_score


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=SEED)


# %%
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Linear Regression
linear_reg = LinearRegression()
linear_scores = cross_val_score(linear_reg, X_train, y_train, cv=5, scoring='r2')
print("Linear Regression Cross-Validation R2 Scores:", linear_scores)


# Training on the train data
linear_reg.fit(X_train, y_train)
y_pred = linear_reg.predict(X_test)
coefficients = linear_reg.coef_
intercept = linear_reg.intercept_

# Print the linear equation
equation = "y = "
for i in range(len(coefficients)):
    equation += f"({coefficients[i]} * {X.columns[i]}) + "
equation += f"{intercept}"
print("Linear Equation:", equation)

test_rmse = np.sqrt(mean_squared_error(y_test, y_pred))
test_r2 = r2_score((y_test), (y_pred))
print(f"Linear Regression rmse on test set: {test_rmse}")
print(f"Linear Regression R2 on test set: {test_r2}")

# %%
plt.figure(figsize=(8, 6))
plt.scatter(y_test, y_pred)
plt.title("Actual vs. Predicted on Linear Regression model")
plt.xlabel("Actual Values")
plt.ylabel("Predicted Values")
plt.plot([min(y_test), max(y_test)], [min(y_test), max(y_test)],color='red', linestyle='-')
# plt.xlim(0, 12)  # Limit the x-axis to 0 and 10
# plt.ylim(0, 12)  # Limit the y-axis to 0 and 10
plt.show()


