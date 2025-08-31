# import pandas as pd

# df = pd.read_csv('netflix_titles.csv')

# print(df.to_string())


# Series

# import pandas as pd

# a = [10,30,40,60]

# value = pd.Series(a)

# print(value)

# dataf = {
#     "names" : ["live", "tech", "india"],
#     "age" : [20,30,50]
# }

# value = pd.DataFrame(dataf)

# print(value)


# import pandas as pd

# df = pd.read_csv('data.csv')
# df['Date'] = pd.to_datetime(df['Date'], format='mixed')
# df.dropna(subset=['Date'], inplace = True)
# print(df.to_string())


# import matplotlib.pyplot as plt
# import numpy as np

# xpoints = np.array([0, 6])
# ypoints = np.array([0, 250])

# plt.plot(xpoints, ypoints)
# plt.show()


# import matplotlib.pyplot as plt
# import numpy as np

# xpoints = np.array([1, 2, 6, 8 ,10 , 12])
# ypoints = np.array([3, 8, 1, 10 , 12 , 0.2])

# plt.plot(xpoints, ypoints)
# plt.show()



# import matplotlib.pyplot as plt
# import numpy as np

# ypoints = np.array([3, 8, 1, 10])

# plt.plot(ypoints, color = '#6DD6DA')
# plt.show()

