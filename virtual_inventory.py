"""Pure, database-neutral row plan for a virtual continuous inventory.

The UI builds widgets only for the rows in the viewport. All parts stay in
this compact list, but Qt does not create hundreds of offscreen cards.
"""
from bisect import bisect_left, bisect_right
from collections import Counter


def build_virtual_rows(parts, columns):
    """Produce full-width section headings and complete card rows.

    Parts are already sorted (normal before spare, then by color/size).
    Headings are preserved for every color; empty slots can occur only in the
    last row *within* a color section, not because of page boundaries.
    """
    columns=max(1,int(columns))
    rows=[]
    counts=Counter((bool(p['spare']),str(p['color'])) for p in parts)
    last_spare=None
    last_color=None
    batch=[]
    for p in parts:
        spare=bool(p['spare'])
        color=str(p['color'])
        if spare!=last_spare or color!=last_color:
            if batch:
                rows.append(('parts',tuple(batch)));batch=[]
            if spare!=last_spare:
                rows.append(('heading','Резервни части' if spare else 'Основни части'))
                last_spare=spare
            rows.append(('heading',f'{color}  ·  {counts[(spare,color)]} вида части'))
            last_color=color
        batch.append(p)
        if len(batch)==columns:
            rows.append(('parts',tuple(batch)));batch=[]
    if batch:rows.append(('parts',tuple(batch)))
    return rows


def visible_row_range(offsets,top,viewport_height,overscan=2):
    """The visible row window, including a small prefetch buffer.

    offsets is the prefix sum of pixel heights, length rows+1.
    """
    n=len(offsets)-1
    if n<=0:return (0,0)
    top=max(0,int(top));bottom=top+max(1,int(viewport_height))
    start=max(0,bisect_right(offsets,top)-1-int(overscan))
    end=min(n,bisect_left(offsets,bottom)+int(overscan))
    return start,max(start,end)
