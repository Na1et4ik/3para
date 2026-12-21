from memory_profiler import profile
@profile
def load_data():
    data=[]
    for i in range(1_000_000_000):
        data.append([{'id': i, 'value': str(i)*100}])
    return data
load_data()
