from icrawler.builtin import GoogleImageCrawler
import os

def download_images(model_name, year, total_quantity=45):
  directions = ['frente', 'traseira', 'lateral']
  images_per_direction = total_quantity // len(directions)

  folder = f'dataset/brasileiros/{model_name.lower()} {year}'
  os.makedirs(folder, exist_ok=True)

  crawler = GoogleImageCrawler(storage={'root_dir': folder})

  file_idx = 0
  for direction in directions:
    query = f'{model_name} {year} {direction}'
    crawler.crawl(
      keyword=query,
      max_num=images_per_direction,
      min_size=(200, 200),
      file_idx_offset=file_idx
    )
    file_idx += images_per_direction

# download_images(model_name='honda fit', year=2008, total_quantity=45)
# download_images(model_name='honda fit', year=2014, total_quantity=45)
# download_images(model_name='honda fit', year=2021, total_quantity=45)
# download_images(model_name='hyundai hb20', year=2015, total_quantity=45)
# download_images(model_name='hyundai hb20 sedan', year=2015, total_quantity=45)
# download_images(model_name='hyundai hb20', year=2019, total_quantity=45)
# download_images(model_name='hyundai hb20 sedan', year=2019, total_quantity=45)
# download_images(model_name='hyundai hb20', year=2022, total_quantity=45)
# download_images(model_name='hyundai hb20 sedan', year=2022, total_quantity=45)
# download_images(model_name='chevrolet corsa', year=1994, total_quantity=45)
# download_images(model_name='chevrolet corsa', year=2002, total_quantity=45)
# download_images(model_name='chevrolet corsa wagon', year=2002, total_quantity=45)
# download_images(model_name='chevrolet corsa', year=2012, total_quantity=45)
# download_images(model_name='chevrolet corsa sedan', year=2012, total_quantity=45)
# download_images(model_name='chevrolet onix', year=2016, total_quantity=45)
# download_images(model_name='chevrolet onix sedan', year=2016, total_quantity=45)
# download_images(model_name='chevrolet onix', year=2020, total_quantity=45)
# download_images(model_name='chevrolet onix sedan', year=2020, total_quantity=45)
# download_images(model_name='chevrolet onix', year=2025, total_quantity=45)
# download_images(model_name='chevrolet onix sedan', year=2025, total_quantity=45)
# download_images(model_name='toyota corolla', year=1991, total_quantity=45)
# download_images(model_name='toyota corolla', year=1995, total_quantity=45)
# download_images(model_name='toyota corolla wagon', year=2008, total_quantity=45)
# download_images(model_name='toyota corolla', year=2008, total_quantity=45)
# download_images(model_name='toyota corolla', year=2012, total_quantity=45)
# download_images(model_name='toyota corolla', year=2018, total_quantity=45)
# download_images(model_name='toyota corolla', year=2025, total_quantity=45)
# download_images(model_name='honda civic', year=1992, total_quantity=45)
# download_images(model_name='honda civic', year=2000, total_quantity=45)
# download_images(model_name='honda civic hatch', year=2000, total_quantity=45)
# download_images(model_name='honda civic', year=2006, total_quantity=45)
# download_images(model_name='honda civic', year=2011, total_quantity=45)
# download_images(model_name='honda civic', year=2016, total_quantity=45)
# download_images(model_name='honda civic', year=2021, total_quantity=45)
# download_images(model_name='honda civic hatch', year=2021, total_quantity=45)
# download_images(model_name='honda civic', year=2025, total_quantity=45)
# download_images(model_name='honda hrv', year=1999, total_quantity=45)
# download_images(model_name='honda hrv', year=2014, total_quantity=45)
# download_images(model_name='honda hrv', year=2021, total_quantity=45)
# download_images(model_name='fiat palio', year=1996, total_quantity=45)
# download_images(model_name='fiat palio', year=2001, total_quantity=45)
# download_images(model_name='fiat palio', year=2004, total_quantity=45)
# download_images(model_name='fiat palio', year=2008, total_quantity=45)
# download_images(model_name='fiat palio', year=2018, total_quantity=45)
download_images(model_name='toyota yaris', year=2018, total_quantity=45)

