# Images

## Real first

Search our own footage and listing photos before generating anything: the
marketing videos folder, final ads, the vault's video folders and recent
downloads. The cover should be real.

## Pulling a frame from video

- Use the highest-quality copy of the clip (the original or the export with the
  highest bitrate), not a compressed social version.
- Avoid speed-ramped or fast moments: they are motion-blurred. Sample the slow
  parts (a walk over the plot, a pause) at 4 to 6 frames per second and keep the
  sharpest frame by edge variance on the area that will be visible, for example:

  ```python
  from PIL import Image, ImageFilter, ImageStat
  score = ImageStat.Stat(Image.open(f).convert("L").crop(box)
                         .filter(ImageFilter.FIND_EDGES)).var[0]
  ```

- Crop out burned-in text, phone numbers and corner brackets. Check the top and
  bottom 80 px of the crop: text that sits under the cover's sand band still
  shows as a ghost. A crop scaled up by a few percent is fine.
- Blur residents' faces, always children's.

## Generating the gaps

Use the house fal tool (`gpt-image-2`, ratio 4:5, medium quality, about $0.042
per image), stating the total cost first. Prompts: candid documentary
photograph, Ouagadougou, Burkina Faso, natural muted colours, Black Burkinabè
people when people appear, faces out of frame when the scene implies fraud, no
readable text, no letters, no logos. One prompt per slide, on its topic
(papers, a stamp, cash changing hands, a mairie, boundary markers, a handshake
on a plot, an aerial subdivision, a notary signing, a house going up).
