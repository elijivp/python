import cv2  # importing cv

def binshow(im):
  alpha = im[:, :, 3]
  binary = ~alpha
  cv2.imshow("Png -> black&white", binary)

def spritesheetgen(stepdegrees, columns, rotateable, filename_in):
  origin = cv2.imread(filename_in, -1)

  (oh, ow) = origin.shape[:2]
  # (cX, cY) = (ow // 2 - 1, oh // 2 - 1)
  (cX, cY) = (ow/2.0, oh/2.0)
  # print((oh,ow), (cX,cY))

  im_by_cols = None
  im_by_rows = None
  ccount = 0
  angles = list(range(90, -90-stepdegrees, -stepdegrees))
  for i in range(len(angles)):
    M = cv2.getRotationMatrix2D((cX, cY), angles[i], scale=1.0)
    rotated = cv2.warpAffine(origin, M, (ow, oh)) if rotateable else origin.copy()

    if im_by_cols is None:
      im_by_cols = rotated
    else:
      im_by_cols = cv2.hconcat([im_by_cols, rotated])

    print(i, im_by_cols.shape[:2])

    ccount += 1
    if ccount >= columns:
      if im_by_rows is None:
        im_by_rows = im_by_cols
      else:
        im_by_rows = cv2.vconcat([im_by_rows, im_by_cols])
      im_by_cols = None
      ccount = 0

    if i == len(angles)-1 and ccount != 0:
      im_empty = origin.copy()
      im_empty[:] = im_empty[0,0]
      for j in range(columns-ccount):
        im_by_cols =cv2.hconcat([im_by_cols, im_empty])
      im_by_rows = cv2.vconcat([im_by_rows, im_by_cols])

  fnproc = filename_in.rsplit(".")
  FILENAME_OUT = fnproc[0] + "set." + fnproc[1]
  cv2.imwrite(FILENAME_OUT, im_by_rows)
  return im_by_rows

if __name__ == '__main__':
  STEP = 3
  COLS = 10
  ROTATEABLE = True
  FILENAME_IN = r"/home/elijah/projects/grant/bin/uss/ims_sprites/cl100/clX.png"

  # anglecast = lambda x: int(x/STEP + 0.5)
  # angles = list(range(90, -90-STEP, -STEP))
  # # print([(angles[i], anglecast(angles[i])) for i in ])
  # # print([(a, anglecast(a)*STEP, abs(a - anglecast(a)*STEP)) for a in angles])
  # for i in range(180):
  #   print((i, anglecast(i)*STEP, (i - anglecast(i)*STEP), (anglecast(i), anglecast(anglecast(i)*STEP))))


  result = spritesheetgen(STEP, COLS, ROTATEABLE, FILENAME_IN)
  # binshow(result)
  # cv2.waitKey(0)