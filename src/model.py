
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def train_linear_regression(X_train, y_train, X_test, y_test):
    model = LinearRegression()
    model.fit(X_train, y_train)
    preds = model.predict(X_test)

    metrics = {
        'MAE': mean_absolute_error(y_test, preds),
        'RMSE': mean_squared_error(y_test, preds, squared=False),
        'R2': r2_score(y_test, preds)
    }
    return model, preds, metrics


def train_random_forest(X_train, y_train, X_test, y_test, n_estimators=300):
    model = RandomForestRegressor(
        n_estimators=n_estimators,
        random_state=42
    )
    model.fit(X_train, y_train)
    preds = model.predict(X_test)

    metrics = {
        'MAE': mean_absolute_error(y_test, preds),
        'RMSE': mean_squared_error(y_test, preds, squared=False),
        'R2': r2_score(y_test, preds)
    }
    return model, preds, metrics
