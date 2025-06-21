import scipy.io

meta = scipy.io.loadmat('dataset/stanford-cars/car_devkit/devkit/cars_meta.mat')
class_names = [c[0] for c in meta['class_names'][0]]

with open('car_classes.txt', 'w') as f:
  for name in class_names:
    f.write(f'{name}\n')

print(f'Class names saved to car_classes.txt. Total classes: {len(class_names)}')
