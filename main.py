from scraper import data
from future_val import stock,portfolio

if __name__ == "__main__":
    d=data("KO")

    ko=stock(
        name     ="coke",
        price    =d.get_price(),
        eps_history = d.get_eps(),
        bv_history  = d.get_bv(),
        low_pe      = 18.0          # still manual for now
    )
    ko.report()
