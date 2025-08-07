import numpy as np, pandas as pd, tensorflow as tf
from earthquake_sentinel.store import QuakeStore
from earthquake_sentinel.config import settings

class AftershockLSTM:
    def __init__(self, lookback=30):
        self.lookback = lookback
        self.model = self.load_model() or self._build()

    def _build(self):
        model = tf.keras.Sequential([
            tf.keras.layers.LSTM(64, return_sequences=True),
            tf.keras.layers.LSTM(32),
            tf.keras.layers.Dense(1, activation='relu')
        ])
        model.compile(optimizer='adam', loss='mse')
        return model

    def load_model(self):
        if settings.model_path.exists():
            return tf.keras.models.load_model(settings.model_path)
        return None

    def save_model(self):
        self.model.save(settings.model_path)

    def prepare(self):
        rows = QuakeStore.fetch()
        df = pd.DataFrame(rows)
        df = df.sort_values("time")
        timeseries = df["mag"].values
        X,y = [],[]
        for i in range(len(timeseries)-self.lookback):
            X.append(timeseries[i:i+self.lookback])
            y.append(timeseries[i+self.lookback])
        X = np.array(X)[..., np.newaxis]
        y = np.array(y)
        return X,y

    def train(self, epochs=20):
        X,y = self.prepare()
        self.model.fit(X,y, epochs=epochs, verbose=0)
        self.save_model()

    def predict_next(self):
        rows = QuakeStore.fetch()
        if len(rows) < self.lookback:
            return None
        recent = [r["mag"] for r in rows[-self.lookback:]]
        X = np.array(recent)[np.newaxis,...,np.newaxis]
        return float(self.model.predict(X)[0])
