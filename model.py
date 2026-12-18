from sklearn.linear_model import PoissonRegressor
from sklearn.metrics import mean_poisson_deviance
import pandas as pd
from data import source


def compare(d):
    if (d.Holders <= 0).any() or (d.Claims < 0).any() or d.isna().any().any():
        raise ValueError('Invalid exposure or count')
    scores = []
    for area in sorted(d.District.unique()):
        train, test = d[d.District != area], d[d.District == area]
        x = pd.get_dummies(train[['Group','Age']], dtype=float)
        y = pd.get_dummies(test[['Group','Age']], dtype=float).reindex(columns=x.columns, fill_value=0)
        model = PoissonRegressor(alpha=.001).fit(x, train.Claims/train.Holders,
                                                 sample_weight=train.Holders)
        expected = model.predict(y) * test.Holders
        pooled = test.Holders * train.Claims.sum()/train.Holders.sum()
        scores.append([area, test.Holders.sum(), test.Claims.sum(), expected.sum(),
                       test.Claims.sum()/expected.sum(), mean_poisson_deviance(test.Claims, expected),
                       mean_poisson_deviance(test.Claims, pooled)])
    return pd.DataFrame(scores, columns=['district','holders','observed','expected','actual_expected',
                         'model_deviance','pooled_deviance']).set_index('district')


def run():
    d = source()
    compare(d[d.Holders >= 10]).to_csv('sensitivity.csv', float_format='%.5f')
    return compare(d)
