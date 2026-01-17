
import scipy.io as sio

def load_battery_cycles(mat_path: str, battery_id: str):
    '''
    Load NASA Li-ion battery .mat file and return cycle array.
    '''
    mat = sio.loadmat(mat_path)
    battery = mat[battery_id][0][0]
    return battery['cycle'][0]
