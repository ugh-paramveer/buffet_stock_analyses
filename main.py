from scraper import data
from future_val import stock,portfolio

if __name__ == "__main__":
    d=data("KO")
    c=data("COALINDIA.NS")

    ko=stock(
        name     ="coke",
        price    =d.get_price(),
        eps_history = d.get_eps(),
        bv_history  = d.get_bv(),
        low_pe      = 18.0          # still manual for now
    )
    ko.report()

    cil=stock(
        name     ="COALINDIA.NS",
        price    =c.get_price(),
        eps_history = c.get_eps(),
        bv_history  = c.get_bv(),
        low_pe      = 7.0
     )
    cil.report()
