"""Shared physical location cards for Flow and Blender. Measurements in metres."""
import re

# keywords, fixed geography, hero detail, sound
CARDS={
'flat':('flat apartment home livingroom','Domestic interior. Inspect the bundled room before locking the axis.','A familiar object out of place','Fabric and distant neighbours'),
'classroom':('school classroom teacher student pupils','School room. Confirm the desk rows and teacher sightline.','A note changes hands','Chair scrape and chalk'),
'cafe':('cafe coffee coffeeshop barista restaurant','Cafe interior. Check the service route and seating before staging.','A cup left untouched','Porcelain and overlapping voices'),
'street':('street alley pavement sidewalk town','Urban exterior. Confirm crossings and keep screen direction.','A figure framed by a doorway','Footsteps on stone'),
'watchshop':('watchshop watchmaker clockmaker watches clockwork horologist watch repair workshop','Pine plank floor, divided rear window on the left, clock wall on the right, horizontal oak workbench behind the actor.','Loose brass gear on the 0.94 m bench','Escapement ticks stop just before the reveal'),
'bakery':('bakery bakehouse bread baker oven loaves pastry','Tiled bakehouse, brick oven on the right, left bread rack and preparation table.','Scored loaves and a rolling pin','Fire crackle, crust breaking'),
'library':('library books librarian bookstore archive bookbinder stacks','Tall bookcases flanking the rear window, reading table behind the actor and shaded lamp to the right.','An open book at table centre','Paper sliding over oak'),
'station':('train station platform railway railroad departure tracks ticket','Clock above a platform bench, striped safety edge and tracks beyond the canopy.','Face of the brass station clock','Steel wheel rhythm under the roof'),
'greenhouse':('greenhouse conservatory botanical nursery seedlings gardener botanist','Iron glazing ribs, pitched roof and raised planting tables along the side aisles.','Terra-cotta seedling pots','Condensation dripping onto broad leaves'),
'harbor':('harbor harbour dock pier quay fishing boat seaside port waterfront','Weathered pier ends at the water, rope railing on the right and moored sailboat beyond.','Coiled rope near the left bollard','Hull knocking against pilings'),
'market':('market bazaar marketplace vendor stall fruit produce','Open stone square, striped awning and slatted fruit crates across the back.','One differently coloured apple','Canvas snapping above quiet bargaining'),
'observatory':('observatory telescope astronomer stargazing astronomy planetarium','Dark circular gallery with an open sky slot, brass telescope right of centre and an orbital model on the left.','Telescope sight line toward the open roof','Slow bearing click and wind')}
ORIGINAL=('flat','classroom','cafe','street')
LOOKS=('sunrise','day','rain','night')


def select(brief,place=None,look=None):
    tokens=set(re.findall('[a-z]+',brief.lower()))
    ranks=sorted(((len(tokens & set(card[0].split())),key) for key,card in CARDS.items()),reverse=True)
    if place is None:
        if not ranks[0][0]:
            return None
        place=ranks[0][1]
    if look is None:
        look=next((k for k,words in [('night','night midnight moonlit evening dusk stars'),
             ('rain','rain rainy storm overcast'),('sunrise','dawn morning sunrise')]
             if tokens & set(words.split())), 'day')
    if place not in CARDS or look not in LOOKS:
        raise ValueError('Unknown set or lighting preset')
    _,layout,detail,sound=CARDS[place]
    return dict(place=place,look=look,layout=layout,detail=detail,sound=sound,
                source='bundled' if place in ORIGINAL else 'procedural',
                alternatives=[k for score,k in ranks if score and k!=place][:2])
