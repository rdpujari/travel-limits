# Travel Limits · Narration

Narrated by George using ElevenLabs Eleven v4. The video contains speech only.

## 00:00:00

Watch the microscope on the left. The controller asks it to move. The image stays the same. Should the controller try again, or turn back?

## 00:00:09

This is a replay from a scanning electron microscope simulator. On field twenty-six, the fourth request hits a travel limit. Even a blocked request costs an image.

## 00:00:20

Without a safeguard, the controller uses all fifty images and times out. When it reverses, it reaches the expert setting on image sixteen.

## 00:00:30

Over five hundred and twelve starts, reversing added eighty-four correct stops, but also five wrong ones. And when we moved the limit right up to the target, a sideways step worked just as well.

## 00:00:43

That controller had already seen all eight fields. Could we improve focus and correct astigmatism on fields left out of training?

## 00:00:51

We tried a different approach. Take two images, one on either side of focus. Use the change in edge contrast to predict a correction on all three axes. Then search locally.

## 00:01:04

We tested forty volumes, with the same thirty-two starting positions per volume for every method. Each controller had fifty images to stop at the exact reference.

## 00:01:14

With the standard simulator margin, local search alone succeeded four hundred and twenty-five times. The learned controller alone managed just sixty-eight. Together, they reached eight hundred and eighty.

## 00:01:27

The combination improved results on thirty-four volumes and tied on six. It still stopped in the wrong place three hundred and ninety times.

## 00:01:36

When we held out entire acquisition dates, correct stops fell to eight hundred and nineteen. The dataset doesn't identify separate specimens.

## 00:01:45

That leaves a clear next test. Try new specimens and measure what happens when the microscope itself has to make each move.
