from statsmodels.nonparametric.smoothers_lowess import lowess
import numpy as np
import pandas as pd
from scipy.signal import savgol_filter


class SmoothingAlgo:
    def __init__(self, series):
        self.series = series

    def moving_average(self, window_size, center = True):
        if center:
            return self.__reflection_padding(int(window_size-1/2)).rolling(window = window_size, center=center).mean()
        return self.series.rolling(window = window_size, center=center).mean()

    def lowess(self, fraction):
        smooth = lowess(self.series.values,
                          self.series.index,
                          frac=fraction,
                          return_sorted=False)

        return pd.Series(smooth, index = self.series.index)

    def savitzky_golay(self, window_len, polyorder):
        smooth = savgol_filter(self.series, window_len, polyorder, mode = "mirror")
        return pd.Series(smooth, index = self.series.index)

    def fourier(self, keep = 10):
        fft = np.fft.fft(self.series)
        fft_filtered = np.copy(fft)
        fft_filtered[keep:-keep] = 0
        smoothed = np.fft.ifft(fft_filtered).real
        trend = pd.Series(smoothed, index=self.series.index)
        self.trend = trend
        return trend

    def __reflection_padding(self, window):
        left = self.series[1:window + 1][::-1]
        right = self.series[-window - 1:-1][::-1]
        return pd.Series(np.concatenate([left, self.series, right]))
