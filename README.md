# TextGrid_preprocessing
## What wanna 
TextGrid with tags -> plain sentence list and sl number what where is the sl character in sentence.
## How to treat TextGrid in Python
Read [TextGirdTools API](https://textgridtools.readthedocs.io/en/stable/api.html).
### In my code
- Wanna change(interval, text)  
I make a new tier and add tier to new TextGrid.
These codes doesn't change the original TextGrid.
```python
# make TextGrid
new_textGrid = tgt.core.TextGrid()
# make tier of TextGrid
new_tier = tgt.core.IntervalTier(start_time=...,end_time=...,name=...)
# add Interval to tier
new_interval = tgt.core.Interval(start_time=..., end_time=..., text=...)
# new_interval to new_tier
new_tier.add_interval(new_interval)
```


## remove_tags funtion
### remove target
The field of tags defined by "()", "{}" or "<>". 
xxx is some words
- (? xxx)
- (cough xxx)
- (N xxx)
- (name xxx)
- {laugh}
- {cough}
- {breath}
- \<P>
### how to remove
1. ゴリ押し  
{laugh},{couth},{breath}はstr.replace("")で無くす．
(tag xxx)は"(tag"と")"を無くす
