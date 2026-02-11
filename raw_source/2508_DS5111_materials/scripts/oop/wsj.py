from base import GainerBase

class GainerWSJ(GainerBase):
    def __init__(self):
        pass

    def download_html(self):
        print("wsj html download") 

    def extract_csv(self):
        print("wsj csv create") 

    def normalize_data(self):
        print("wsj normalize csv") 


if __name__=="__main__":

    wsjgainer = GainerWSJ()

    wsjgainer.download_html()
    wsjgainer.extract_csv()
    wsjgainer.normalize_data()
