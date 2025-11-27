from typing import List

citations=[3,0,6,1,5]
citations [:]= sorted(citations, reverse=True)

def hIndex(citations: List[int]) -> int:

    h=0

    for i in range(len(citations)):

        if(citations[i] >= i+1):
            h = i+1

        else:
            break

    print(h)
    return h

hIndex(citations)