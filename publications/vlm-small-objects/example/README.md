# How to read the saved responses for drawing d029

The four calls on separate views located all three targets. The upper left view also produced nine unmatched locations. The full drawing produced one correct location. These records come from Gemini 3.8 Flash on LegendSpot, run 0.

Every request contains the system instruction, the reference image, the drawing or view, and the user message, in that order. The reply uses JavaScript Object Notation (JSON), a text format that pairs field names with values. The fields cx and cy specify the horizontal and vertical coordinates of the symbol centre. The text below comes directly from the released experiment code. The reply blocks preserve the original model output, including any formatting marks. The [machine-readable record](requests.json) preserves whitespace, image paths, annotations, raw text, coordinates and usage.

## Reference image

Every call starts with this same 32 × 28 pixel reference from the legend.

![The reference contains a small circle with crossing strokes.](../figures/reference.png)

## Whole drawing

The model saw the full 1,217 × 1,107 pixel drawing. The system requested pixels. The study calibrated Gemini 3.8 separately and interpreted both coordinates on a scale from 0 to 1,000. With that convention, the reported location is about (1,040.5, 266.8) pixels from the upper left. The annotated centre is (1,042.41, 269.83).

![The full input drawing contains three annotated targets.](../figures/drawing.png)

### System instruction for the full drawing

~~~~text
You are a precise engineering drawing analysis assistant.

You will be shown a reference image of ONE target symbol, followed by a full
engineering drawing. Your task is to count every instance of that target
symbol in the drawing.

The drawing image is 1217x1107 pixels. All coordinates you output
must be in this image's pixel space, where (0,0) is the top-left corner.

Respond with ONLY a JSON object (no markdown, no backticks, no commentary). Format:
{
  "target_type": "target_symbol",
  "count": <integer>,
  "shapes": [
    {"type": "target_symbol", "cx": <pixel_x>, "cy": <pixel_y>},
    ...
  ]
}

The "shapes" array should contain one entry per instance of the target symbol
you found, with its center pixel coordinate. The "count" must equal the length
of "shapes". Count only symbols matching the reference image; do NOT count
other symbols, text labels, or drawing linework.
~~~~

### User message for the full drawing

~~~~text
The first image is the reference crop of the target symbol (taken from this
drawing's legend). The second image is the full drawing.

Count every instance of the target symbol in the full drawing. Instances may
vary slightly in scale or rotation but share the reference's distinctive shape.

Respond with JSON only. Be thorough; do not miss any instances, do not invent ones.
~~~~

### Response for the full drawing

~~~~text
```json
{
  "target_type": "target_symbol",
  "count": 1,
  "shapes": [
    {"type": "target_symbol", "cx": 855, "cy": 241}
  ]
}
```
~~~~

## Separate views

Each call used the following instructions and the same reference. Each square input is 658 × 658 pixels. A blue frame marks the part to score. White padding beyond the frame is ignored. The published experiment code reconstructs the views from the original drawing and draws the frame before sending the image. The [replay script](../replay.py) checks the results from the saved responses.

### System instruction for each view

~~~~text
You are a precise engineering drawing analysis assistant.

You will be shown a reference image of ONE target symbol, followed by one tile
of a larger engineering drawing. Your task is to find every instance of that
target symbol whose center lies inside the blue rectangle drawn on the tile.
The area outside the blue rectangle is context only.

Report coordinates normalized to the tile: x and y each range from 0 to 1000,
where (0,0) is the top-left corner and (1000,1000) is the bottom-right corner of the tile.

Respond with ONLY a JSON object (no markdown, no backticks, no commentary). Format:
{
  "target_type": "target_symbol",
  "count": <integer>,
  "shapes": [
    {"type": "target_symbol", "cx": <x_0_to_1000>, "cy": <y_0_to_1000>},
    ...
  ]
}

The "shapes" array should contain one entry per instance of the target symbol
whose center is inside the blue rectangle, with its center coordinate (0-1000 normalized).
The "count" must equal the length of "shapes". Count only symbols matching the
reference image; do NOT count other symbols, text labels, or drawing linework.
If there is no instance inside the rectangle, return a count of 0 and an empty list.
~~~~

### User message for each view

~~~~text
The first image is the reference crop of the target symbol (taken from the
drawing's legend). The second image is one tile of the full drawing.

Count every instance of the target symbol whose center is inside the blue
rectangle. Instances may vary slightly in scale or rotation but share the
reference's distinctive shape.

Respond with JSON only. Be thorough; do not miss any instances, do not invent ones.
~~~~

### Upper left view

All nine locations fall outside the matching tolerance of any target. The upper left corner of this view is at (0, 0) pixels in the source drawing. Horizontal coordinates increase to the right and vertical coordinates increase downwards.

![All nine locations fall outside the matching tolerance of any target.](../figures/tile-0-0.png)

~~~~text
```json
{
  "target_type": "target_symbol",
  "count": 9,
  "shapes": [
    {"type": "target_symbol", "cx": 384, "cy": 147},
    {"type": "target_symbol", "cx": 662, "cy": 361},
    {"type": "target_symbol", "cx": 540, "cy": 381},
    {"type": "target_symbol", "cx": 385, "cy": 414},
    {"type": "target_symbol", "cx": 259, "cy": 444},
    {"type": "target_symbol", "cx": 477, "cy": 469},
    {"type": "target_symbol", "cx": 326, "cy": 503},
    {"type": "target_symbol", "cx": 250, "cy": 615},
    {"type": "target_symbol", "cx": 284, "cy": 772}
  ]
}
```
~~~~

### Upper right view

The reported location matches the target on the right wall. The upper left corner of this view is at (626, 0) pixels in the source drawing. Horizontal coordinates increase to the right and vertical coordinates increase downwards.

![The reported location matches the target on the right wall.](../figures/tile-1-0.png)

~~~~text
{
  "target_type": "target_symbol",
  "count": 1,
  "shapes": [
    {"type": "target_symbol", "cx": 631, "cy": 404}
  ]
}
~~~~

### Lower left view

Both reported locations match the targets by the curved counter. The upper left corner of this view is at (0, 628) pixels in the source drawing. Horizontal coordinates increase to the right and vertical coordinates increase downwards.

![Both reported locations match the targets by the curved counter.](../figures/tile-0-1.png)

~~~~text
```json
{
  "target_type": "target_symbol",
  "count": 2,
  "shapes": [
    {"type": "target_symbol", "cx": 724, "cy": 208},
    {"type": "target_symbol", "cx": 737, "cy": 393}
  ]
}
```
~~~~

### Lower right view

The model returned an empty list for a region with no targets. The upper left corner of this view is at (626, 628) pixels in the source drawing. Horizontal coordinates increase to the right and vertical coordinates increase downwards.

![The model returned an empty list for a region with no targets.](../figures/tile-1-1.png)

~~~~text
```json
{
  "target_type": "target_symbol",
  "count": 0,
  "shapes": []
}
```
~~~~

## Provenance

Junzhe Shi, Yuan Gan and Shida Jiang released [the drawing and annotations](https://github.com/shijunzhe/vlm-small-objects/tree/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6/data/redp40/redp_x40), [whole responses](https://github.com/shijunzhe/vlm-small-objects/blob/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6/experiments/results_gen/A1_gem38_run0.jsonl) and [view responses](https://github.com/shijunzhe/vlm-small-objects/blob/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6/experiments/results_cs/redp/CS_gem38_run0.jsonl) under [Creative Commons Attribution NonCommercial 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The reference and full drawing are unchanged. The four inputs were reconstructed with the authors’ view generator. The marked comparison in the article adds overlays. See [data terms](LICENSE-DATA) and the [software license](LICENSE).

The released [whole prompt](https://github.com/shijunzhe/vlm-small-objects/blob/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6/experiments/e2_redpx_order.py), [view prompt](https://github.com/shijunzhe/vlm-small-objects/blob/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6/experiments/mech.py), [view construction](https://github.com/shijunzhe/vlm-small-objects/blob/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6/experiments/cs_rule.py) and [scoring code](https://github.com/shijunzhe/vlm-small-objects/blob/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6/experiments/cs_analyze.py) specify the transformation. The whole and view prompts differ. The paired results compare complete procedures.

[Return to the article](../README.md#examples-and-counterexamples)
