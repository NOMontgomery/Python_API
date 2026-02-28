from bs4 import BeautifulSoup
import requests
import re
n = 1
if n != 1:
    url = "https://coinmarketcap.com"
    result = requests.get(url).text
    doc = BeautifulSoup(result, "html.parser")

    tbodys = doc.tbody
    trs = tbodys.contents

    print(trs[0].next_sibling)#something to remember
    print(trs[1].previous_sibling)#somthign to remember
    print(trs[0].next_siblings)# generates objects
    print(list(trs[0].next_sibling))# converts to a list best to turn into list
    print(trs[0].parent)#give tag above
    print(trs[0].parent.name,"\nanswer below")# using name will give name of the tag
    print(trs[0].descendants,"\nthis is a test") #example of it generating a object
    print(list(trs[0].descendants))# give everything that come before or inside this tag must add list or return object give everything
    print(trs[0].contents)#work the same as descendants
    print(trs[0].children)#work the same as descendants different will just give the tags inside the table row tag



    prices ={}
    for tr in trs[:15]:#['will the search where to start in tag':'what number you put here will place a limit in tag']
        name, price = tr.contents[2:4]
        fixed_name = name.p.string# adding string will get you the html inner text
        fixed_price = price.span.string
        prices[fixed_name] = fixed_price# prints a dictorary
        print(f'{fixed_name, fixed_price}\n{'-' * 100}')
else:
    pass


search_term = input("Search")
urls = [f"https://www.newegg.com/p/pl?d={search_term}",
        f"https://www.microcenter.com/search/search_results.aspx?Ntt={search_term}&searchButton=search&storeid=085",
        f"https://www.microcenter.com/search/search_results.aspx?Ntt={search_term}&searchButton=search&storeid=081"]
for url in urls:
    page = requests.get(url).text
    doc = BeautifulSoup(page, "html.parser")


    if "newegg" in url:
        print("next")
        # page_text = doc.find(class_="list-tool-pagination-text").strong# this is find the tag for page number
        # # [is used to get the what part of the element you want.][:-1]this will remove the last element
        # pages = int(str(page_text).split("/")[-2].split(">")[-1][:-1])
        # print(page_text)
        # get_request(page_text, pages)
        #
        # print(pages)
        #1 is there so we don't start at zero and we want to increase the pages by 1 for every page
        items_found = {}
        page = 1
        while page <= 3:
            newegg_url = f"https://www.newegg.com/p/pl?d={search_term}&page={page}"
            newegg_page = requests.get(url).text
            doc = BeautifulSoup(newegg_page, "html.parser")
            #This will only search inside in the element with info we need
            div = doc.find(class_="item-cells-wrap border-cells short-video-box items-list-view is-list")
            # we use re.compile will match any text that contains the search term
            items = div.find_all(text=re.compile(search_term))
            for item in items:
                parent = item.parent
                link = None
                if parent.name != "a":
                    continue
                link = parent['href']
                # print(link)
                next_parent = item.find_parent(class_="item-container position-relative")
                price = next_parent.find(class_="price-current").strong.string
                items_found[item]= {"price": price, "link": link}
                # print(price)

                # print(f"{item}\n{'_' * 100}\n{page}")

                print(f"{items_found}")

            page += 1
            print(f"{page}\n{newegg_url}")

    elif url.endswith("085"):
        print(url)
        items_found = {}
        page = 1
        # while page <= 3:
        microcenter_url = f"https://www.microcenter.com/search/search_results.aspx?Ntt={search_term}&page={page}"
        print(microcenter_url)
        microcenter_page = requests.get(microcenter_url).text
        doc = BeautifulSoup(microcenter_page, "html.parser")
        # This will only search inside in the element with info we need
        div = doc.find(ul= '==')
        print(div)
        # we use re.compile will match any text that contains the search term
        items = div.find_all(text=re.compile(search_term))
        print(items)
        for item in items:
            parent = item.parent
            link = None
            if parent.name != "a":
                continue
            link = parent['href']
            # print(link)
            next_parent = item.find_parent(class_="item-container position-relative")
            price = next_parent.find(class_="price-current").strong.string
            items_found[item] = {"price": price, "link": link}
            print(price)

            print(f"{item}\n{'_' * 100}\n{page}")

            print(f"{items_found}")

        page += 1
        print(f"{page}\n{newegg_url}")

    else:
        pass
# print(prices)





