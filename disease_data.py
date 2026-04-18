DISEASE_DATA = {
    "apple-apple-scab": {
        "name": "Apple Scab",
        "slug": "apple-apple-scab",
        "plant_type": "Apple",
        "description": "Apple scab is a fungal disease caused by Venturia inaequalis. It's one of the most serious diseases of apple trees, causing dark, scabby lesions on fruit and foliage.",
        "symptoms": [
            "Olive-green to brown velvety spots on leaves",
            "Distorted or crinkled leaves",
            "Dark, corky, scabby spots on fruit",
            "Premature leaf drop",
            "Stunted fruit growth with cracked skin"
        ],
        "severity": "high",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Apple scab requires a multi-pronged approach combining cultural practices and fungicide applications timed to infection periods.",
            "organic_treatments": [
                "Apply sulfur-based fungicide at bud break and throughout wet periods",
                "Use copper hydroxide spray as a preventive measure",
                "Spray neem oil solution (2% concentration) every 7-10 days",
                "Apply lime sulfur during dormant season"
            ],
            "chemical_treatments": [
                "Myclobutanil (Rally) — apply at green tip through petal fall",
                "Captan fungicide — apply during primary scab season",
                "Mancozeb — protective fungicide for early season coverage",
                "Thiophanate-methyl (Topsin-M) — systemic fungicide for curative action"
            ],
            "prevention": [
                "Plant resistant apple varieties (Liberty, Freedom, Redfree)",
                "Rake and destroy fallen leaves in autumn",
                "Prune to improve air circulation in the canopy",
                "Avoid overhead irrigation; use drip irrigation instead",
                "Apply dormant oil sprays in late winter"
            ]
        }
    },
    "apple-black-rot": {
        "name": "Apple Black Rot",
        "slug": "apple-black-rot",
        "plant_type": "Apple",
        "description": "Black rot is caused by the fungus Botryosphaeria obtusa. It affects leaves, fruit, and bark, potentially causing severe crop losses in warm, humid conditions.",
        "symptoms": [
            "Purple spots on leaves that expand to brown lesions with purple margins",
            "Fruit shows small, purple spots that expand into brown rings",
            "Infected fruit shrinks to a black, mummified state",
            "Cankers on bark with rough, cracked margins",
            "'Frog-eye' leaf spot pattern"
        ],
        "severity": "high",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Black rot control requires removal of infected tissue and protective fungicide programs throughout the growing season.",
            "organic_treatments": [
                "Captan-based organic fungicides at 7-10 day intervals",
                "Copper-based sprays during wet periods",
                "Sulfur dust applied preventively",
                "Biological fungicide with Bacillus subtilis (Serenade)"
            ],
            "chemical_treatments": [
                "Mancozeb — apply from pink bud through harvest",
                "Ziram — effective protectant fungicide",
                "Boscalid + Pyraclostrobin (Pristine) — broad-spectrum systemic",
                "Fluxapyroxad (Merivon) — SDHI fungicide for resistance management"
            ],
            "prevention": [
                "Prune out all dead or diseased wood, cankers, and mummified fruit",
                "Remove wild or abandoned apple trees nearby",
                "Maintain good tree nutrition and avoid water stress",
                "Apply wound paint to pruning cuts"
            ]
        }
    },
    "apple-cedar-apple-rust": {
        "name": "Cedar Apple Rust",
        "slug": "apple-cedar-apple-rust",
        "plant_type": "Apple",
        "description": "Cedar apple rust is a fungal disease requiring two hosts: apple/crabapple and Eastern red cedar or juniper. Bright orange spots are the hallmark sign.",
        "symptoms": [
            "Bright yellow-orange spots on upper leaf surface",
            "Orange tube-like structures on underside of leaves",
            "Distorted fruit with orange spots",
            "Premature defoliation in severe cases",
            "Fruit may develop corky distortions"
        ],
        "severity": "medium",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Rust control involves removing alternate hosts where possible and applying fungicides during the critical infection period in spring.",
            "organic_treatments": [
                "Sulfur fungicide applied from tight cluster through 4 weeks after petal fall",
                "Lime sulfur spray during early spring",
                "Neem oil spray as a preventive"
            ],
            "chemical_treatments": [
                "Myclobutanil — most effective systemic fungicide for rust",
                "Propiconazole — apply at 2-week intervals during infection period",
                "Fenbuconazole (Indar) — excellent systemic control",
                "Trifloxystrobin (Flint) — strobilurin fungicide option"
            ],
            "prevention": [
                "Remove Eastern red cedar and juniper trees within 1-2 miles if possible",
                "Plant resistant apple varieties",
                "Begin fungicide program at tight cluster bud stage",
                "Monitor weather for infection periods (moist conditions, 50-75°F)"
            ]
        }
    },
    "apple-healthy": {
        "name": "Healthy Apple",
        "slug": "apple-healthy",
        "plant_type": "Apple",
        "description": "The apple leaf shows no signs of disease or pest damage. The plant appears to be in good health.",
        "symptoms": [],
        "severity": "none",
        "urgency": "none",
        "treatment": {
            "description": "No treatment required. Continue standard care practices to maintain plant health.",
            "organic_treatments": [],
            "chemical_treatments": [],
            "prevention": [
                "Maintain regular pruning to ensure good air circulation",
                "Apply balanced fertilizer in early spring",
                "Monitor regularly for early signs of disease or pests",
                "Mulch around the base to retain moisture and reduce weeds"
            ]
        }
    },
    "blueberry-healthy": {
        "name": "Healthy Blueberry",
        "slug": "blueberry-healthy",
        "plant_type": "Blueberry",
        "description": "The blueberry plant shows no signs of disease. Plant appears vigorous and healthy.",
        "symptoms": [],
        "severity": "none",
        "urgency": "none",
        "treatment": {
            "description": "No treatment required. Maintain optimal growing conditions.",
            "organic_treatments": [],
            "chemical_treatments": [],
            "prevention": [
                "Maintain soil pH between 4.5-5.5 for optimal growth",
                "Apply acidifying fertilizer (ammonium sulfate) annually",
                "Mulch with pine bark or wood chips",
                "Ensure adequate drainage to prevent root rot"
            ]
        }
    },
    "cherry-powdery-mildew": {
        "name": "Cherry Powdery Mildew",
        "slug": "cherry-powdery-mildew",
        "plant_type": "Cherry",
        "description": "Powdery mildew on cherry is caused by Podosphaera clandestina. It creates white powdery coating on leaves and shoots, distorting young growth.",
        "symptoms": [
            "White powdery coating on leaf surfaces and shoots",
            "Curling and distortion of young leaves",
            "Stunted shoot growth",
            "Early leaf drop",
            "Reduced fruit size in severe infections"
        ],
        "severity": "medium",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Powdery mildew thrives in warm, dry conditions with high humidity. Control requires preventive sprays and improved airflow.",
            "organic_treatments": [
                "Potassium bicarbonate spray (1 tbsp per quart water)",
                "Neem oil spray every 7 days",
                "Sulfur-based fungicide application",
                "Baking soda solution (1 tsp per quart) as a preventive"
            ],
            "chemical_treatments": [
                "Myclobutanil — highly effective systemic fungicide",
                "Trifloxystrobin (Flint) — protective and curative action",
                "Quinoxyfen (Elite) — preventive fungicide with long residual",
                "Bupirimate — specific powdery mildew control"
            ],
            "prevention": [
                "Prune to open up canopy for better air movement",
                "Avoid excessive nitrogen fertilization (promotes susceptible tissue)",
                "Plant resistant varieties",
                "Remove infected shoots during dormant pruning"
            ]
        }
    },
    "cherry-healthy": {
        "name": "Healthy Cherry",
        "slug": "cherry-healthy",
        "plant_type": "Cherry",
        "description": "The cherry plant shows no signs of disease and appears to be in excellent health.",
        "symptoms": [],
        "severity": "none",
        "urgency": "none",
        "treatment": {
            "description": "No treatment needed. Continue standard maintenance.",
            "organic_treatments": [],
            "chemical_treatments": [],
            "prevention": [
                "Apply protective copper sprays before rainy periods",
                "Maintain tree shape through annual pruning",
                "Monitor for brown rot during humid weather"
            ]
        }
    },
    "corn-cercospora-leaf-spot": {
        "name": "Corn Cercospora Leaf Spot (Gray Leaf Spot)",
        "slug": "corn-cercospora-leaf-spot",
        "plant_type": "Corn",
        "description": "Gray leaf spot, caused by Cercospora zeae-maydis, is one of the most yield-limiting diseases of corn. It thrives in warm, humid environments.",
        "symptoms": [
            "Small, rectangular gray-tan lesions with parallel sides running between leaf veins",
            "Lesions expand and turn gray to tan with yellow halos",
            "Severe infection causes entire leaves to die",
            "Lesions typically start on lower leaves and progress upward"
        ],
        "severity": "high",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Management relies heavily on resistant hybrids and fungicide applications during key growth stages.",
            "organic_treatments": [
                "Copper-based fungicide sprays",
                "Biological control with Trichoderma-based products"
            ],
            "chemical_treatments": [
                "Azoxystrobin (Quadris) — apply at VT/R1 growth stage",
                "Propiconazole (Tilt) — effective systemic fungicide",
                "Prothioconazole + Trifloxystrobin (Prosaro) — broad spectrum",
                "Pyraclostrobin (Headline) — preventive and curative"
            ],
            "prevention": [
                "Plant resistant corn hybrids (check with seed supplier)",
                "Practice crop rotation with non-host crops",
                "Incorporate crop residue to reduce inoculum",
                "Avoid late planting dates in high-risk areas"
            ]
        }
    },
    "corn-common-rust": {
        "name": "Corn Common Rust",
        "slug": "corn-common-rust",
        "plant_type": "Corn",
        "description": "Common rust is caused by Puccinia sorghi. It produces brick-red to brown pustules on both leaf surfaces and can significantly reduce yields under severe conditions.",
        "symptoms": [
            "Small, circular to elongated brick-red pustules on both leaf surfaces",
            "Pustules turn dark brown to black as they age",
            "Heavily infected leaves may yellow and die",
            "Pustules can also appear on husks and tassels"
        ],
        "severity": "medium",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Fungicides are effective when applied early. Resistant hybrids are the best long-term strategy.",
            "organic_treatments": [
                "Sulfur-based fungicide applied at first signs of infection",
                "Neem oil as a preventive spray"
            ],
            "chemical_treatments": [
                "Azoxystrobin (Quadris) — apply before disease becomes severe",
                "Trifloxystrobin + Propiconazole (Stratego) — broad spectrum protection",
                "Mancozeb — protective fungicide for early season",
                "Chlorothalonil — contact fungicide option"
            ],
            "prevention": [
                "Select rust-resistant hybrids for your growing region",
                "Scout fields regularly from V6 growth stage onwards",
                "Plant early to avoid peak rust season",
                "Avoid susceptible varieties in areas with history of rust"
            ]
        }
    },
    "corn-northern-leaf-blight": {
        "name": "Corn Northern Leaf Blight",
        "slug": "corn-northern-leaf-blight",
        "plant_type": "Corn",
        "description": "Northern leaf blight is caused by Exserohilum turcicum. It produces distinctive long, cigar-shaped lesions and can cause significant yield losses in susceptible hybrids.",
        "symptoms": [
            "Long (1-6 inch), elliptical, grayish-green lesions that turn tan",
            "Lesions have wavy edges parallel to leaf margins",
            "Dark green or black streaks (bacterial infection) may accompany lesions",
            "Severe infection causes entire field to appear blighted"
        ],
        "severity": "high",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Fungicide application at tasseling is most critical for yield protection. Resistant hybrids are the primary management tool.",
            "organic_treatments": [
                "Copper hydroxide spray as a protective measure",
                "Bacillus subtilis (Serenade) biological fungicide"
            ],
            "chemical_treatments": [
                "Propiconazole + Azoxystrobin — dual-mode action at VT/R1",
                "Metconazole (Caramba) — DMI fungicide for NLB control",
                "Prothioconazole + Bixafen (Trivapro) — three-mode action",
                "Fluxapyroxad + Pyraclostrobin (Priaxor) — preventive and curative"
            ],
            "prevention": [
                "Plant NLB-resistant hybrids (rated 7-9 on resistance scale)",
                "Rotate corn with non-host crops like soybeans or wheat",
                "Till crop residue to reduce overwintering inoculum",
                "Monitor with disease forecasting models for your region"
            ]
        }
    },
    "corn-healthy": {
        "name": "Healthy Corn",
        "slug": "corn-healthy",
        "plant_type": "Corn",
        "description": "The corn plant shows no signs of disease and appears to be growing well.",
        "symptoms": [],
        "severity": "none",
        "urgency": "none",
        "treatment": {
            "description": "No treatment needed.",
            "organic_treatments": [],
            "chemical_treatments": [],
            "prevention": [
                "Scout fields weekly during vegetative stages",
                "Maintain soil fertility with balanced N-P-K program",
                "Practice crop rotation annually"
            ]
        }
    },
    "grape-black-rot": {
        "name": "Grape Black Rot",
        "slug": "grape-black-rot",
        "plant_type": "Grape",
        "description": "Grape black rot is caused by Guignardia bidwellii and is the most destructive grape disease in the eastern US. It can destroy 80% or more of the crop.",
        "symptoms": [
            "Small, yellowish circular spots on leaves that turn brown with dark borders",
            "Tiny black pycnidia visible in lesion centers",
            "Young berries develop small white spots that enlarge and turn brown",
            "Infected berries shrivel and mummify into hard, black 'raisins'",
            "Infected shoots show elongated, dark lesions"
        ],
        "severity": "critical",
        "urgency": "treat_immediately",
        "treatment": {
            "description": "Black rot requires aggressive fungicide programs from bud break through veraison. All mummified berries must be removed.",
            "organic_treatments": [
                "Sulfur fungicide — apply every 7-10 days from bud break",
                "Copper hydroxide — apply early season as protectant",
                "JMS Stylet Oil — suffocant effect on fungal spores"
            ],
            "chemical_treatments": [
                "Myclobutanil (Rally) — most effective, apply from 2-inch shoot stage",
                "Azoxystrobin (Abound) — strobilurin with both protective and curative action",
                "Mancozeb — broad-spectrum protectant, apply on 7-10 day schedule",
                "Trifloxystrobin (Flint) — excellent systemic control"
            ],
            "prevention": [
                "Remove and destroy all mummified berries in fall and spring",
                "Prune to improve air circulation through the canopy",
                "Remove wild grapes nearby that harbor inoculum",
                "Begin fungicide program at bud swell, do not wait for symptoms"
            ]
        }
    },
    "grape-esca": {
        "name": "Grape Esca (Black Measles)",
        "slug": "grape-esca",
        "plant_type": "Grape",
        "description": "Esca is a complex fungal trunk disease of grapevines caused by several fungi including Phaeomoniella chlamydospora. It causes chronic wood decay and acute apoplexy.",
        "symptoms": [
            "Tiger-stripe pattern on leaves (yellow or red interveinal chlorosis with green margins)",
            "Small, dark spots on berries ('black measles' or 'chicken pox' appearance)",
            "Sudden wilting of shoot tips (acute form/apoplexy)",
            "Internal wood shows white rot with dark margins",
            "Eventual vine decline and death"
        ],
        "severity": "critical",
        "urgency": "treat_immediately",
        "treatment": {
            "description": "Esca has no cure once established. Management focuses on slowing progression and protecting new wood.",
            "organic_treatments": [
                "Sodium arsenite (where still legal) — wound protectant",
                "Trichoderma asperellum wound paste — biological wound protectant",
                "Garlic extract foliar sprays have shown some suppressive effect"
            ],
            "chemical_treatments": [
                "Thiophanate-methyl paste applied to pruning wounds",
                "Flusilazole — systemic fungicide with some efficacy against wood pathogens",
                "Fosetyl-Al — systemic treatment to slow disease progression",
                "Wound sealants containing tebuconazole"
            ],
            "prevention": [
                "Apply wound protection paste within 30 minutes of pruning",
                "Prune during dry weather to minimize infection risk",
                "Disinfect pruning tools between vines with 10% bleach solution",
                "Remove and burn severely affected vines",
                "Delay pruning until after the coldest part of winter"
            ]
        }
    },
    "grape-leaf-blight": {
        "name": "Grape Leaf Blight (Isariopsis Leaf Spot)",
        "slug": "grape-leaf-blight",
        "plant_type": "Grape",
        "description": "Grape leaf blight caused by Pseudocercospora vitis causes brown spots on leaves and can lead to premature defoliation, weakening vines.",
        "symptoms": [
            "Irregular dark brown spots with yellow halos on upper leaf surface",
            "Grayish-brown fungal growth on undersides of lesions",
            "Lesions may merge causing large blighted areas",
            "Premature leaf drop in severe cases",
            "Infected petioles may cause leaf drop without obvious spotting"
        ],
        "severity": "medium",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Leaf blight is typically a late-season disease. Fungicide programs for other grape diseases usually provide adequate control.",
            "organic_treatments": [
                "Copper-based fungicide applications",
                "Sulfur spray during warm, humid periods"
            ],
            "chemical_treatments": [
                "Mancozeb — apply every 7-14 days during susceptible period",
                "Captan — effective protectant fungicide",
                "Azoxystrobin — provides good control as part of a rotation",
                "Chlorothalonil — broad-spectrum contact fungicide"
            ],
            "prevention": [
                "Maintain good air circulation through canopy management",
                "Avoid overhead irrigation late in the season",
                "Remove infected leaves and dispose away from vineyard",
                "Balanced nutrition; avoid excessive nitrogen"
            ]
        }
    },
    "grape-healthy": {
        "name": "Healthy Grape",
        "slug": "grape-healthy",
        "plant_type": "Grape",
        "description": "The grapevine shows no signs of disease and appears to be in excellent health.",
        "symptoms": [],
        "severity": "none",
        "urgency": "none",
        "treatment": {
            "description": "No treatment needed.",
            "organic_treatments": [],
            "chemical_treatments": [],
            "prevention": [
                "Maintain regular fungicide program from bud break",
                "Monitor cluster zones for botrytis at veraison",
                "Keep canopy open for air and light penetration"
            ]
        }
    },
    "orange-haunglongbing": {
        "name": "Orange Huanglongbing (Citrus Greening)",
        "slug": "orange-haunglongbing",
        "plant_type": "Orange",
        "description": "Citrus greening (HLB) is caused by Candidatus Liberibacter asiaticus, spread by the Asian citrus psyllid. It is the most devastating citrus disease worldwide with no cure.",
        "symptoms": [
            "Asymmetric yellowing of leaves (blotchy mottle)",
            "Yellowing of leaf veins and adjacent tissue",
            "Small, lopsided fruits that stay green at base",
            "Bitter, salty taste in infected fruit",
            "Premature fruit drop",
            "Twig dieback and tree decline over years"
        ],
        "severity": "critical",
        "urgency": "treat_immediately",
        "treatment": {
            "description": "There is no cure for HLB. Management focuses on removing infected trees to protect others and controlling the psyllid vector.",
            "organic_treatments": [
                "Kaolin clay applications to deter psyllid feeding",
                "Reflective mulches to confuse psyllid",
                "Beneficial insect conservation (parasitic wasps attack psyllids)"
            ],
            "chemical_treatments": [
                "Imidacloprid soil drench — systemic control of Asian citrus psyllid",
                "Spirotetramat (Movento) — systemic insecticide for psyllid nymphs",
                "Fenpropathrin or Bifenthrin — pyrethroid sprays for adult psyllids",
                "Thermotherapy (heat treatment) — experimental, not widely available"
            ],
            "prevention": [
                "Immediately remove and destroy infected trees",
                "Plant only certified disease-free nursery stock",
                "Aggressively control Asian citrus psyllid population",
                "Quarantine regulations must be followed",
                "Report suspected HLB to local agricultural authorities"
            ]
        }
    },
    "peach-bacterial-spot": {
        "name": "Peach Bacterial Spot",
        "slug": "peach-bacterial-spot",
        "plant_type": "Peach",
        "description": "Bacterial spot, caused by Xanthomonas arboricola pv. pruni, is a major peach disease causing fruit blemishes, defoliation, and cankers on twigs and branches.",
        "symptoms": [
            "Small, water-soaked spots on leaves that turn brown and angular",
            "Spots drop out leaving a 'shot-hole' appearance",
            "Yellow halos around leaf lesions",
            "Fruit shows dark, sunken, water-soaked spots",
            "Spring twig cankers with bacterial ooze"
        ],
        "severity": "high",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Bacterial spot requires copper-based bactericides applied early and often during wet weather. Resistant varieties are important.",
            "organic_treatments": [
                "Fixed copper (copper hydroxide, copper sulfate) applications from green tip",
                "Apply copper at 3-5 day intervals during wet, warm weather",
                "Bordeaux mixture as a dormant spray"
            ],
            "chemical_treatments": [
                "Oxytetracycline (Mycoshield) — antibiotic, apply at shuck split",
                "Copper + Mancozeb tank mix for enhanced protection",
                "Kasugamycin (Kasumin) — bactericide option",
                "Fixed copper throughout growing season on tight schedule"
            ],
            "prevention": [
                "Plant resistant peach varieties (Redhaven, Reliance, Contender)",
                "Avoid low-lying areas where frost and humidity concentrate",
                "Remove infected twigs during dormant pruning",
                "Windbreaks can reduce spread of windblown rain"
            ]
        }
    },
    "peach-healthy": {
        "name": "Healthy Peach",
        "slug": "peach-healthy",
        "plant_type": "Peach",
        "description": "The peach tree shows no signs of bacterial or fungal disease.",
        "symptoms": [],
        "severity": "none",
        "urgency": "none",
        "treatment": {
            "description": "No treatment needed. Continue preventive program.",
            "organic_treatments": [],
            "chemical_treatments": [],
            "prevention": [
                "Apply dormant copper spray before bud break",
                "Thin fruit to reduce pest pressure",
                "Monitor for brown rot as harvest approaches"
            ]
        }
    },
    "pepper-bell-bacterial-spot": {
        "name": "Bell Pepper Bacterial Spot",
        "slug": "pepper-bell-bacterial-spot",
        "plant_type": "Bell Pepper",
        "description": "Bacterial spot of pepper is caused by Xanthomonas euvesicatoria. It causes defoliation, fruit spotting, and significant yield loss in warm, wet conditions.",
        "symptoms": [
            "Small, water-soaked spots on leaves and fruit",
            "Spots turn brown with yellow halos",
            "Lesions on fruit appear raised then sunken and scabby",
            "Severe defoliation leaving fruit exposed to sunscald",
            "Stem lesions may girdle young plants"
        ],
        "severity": "high",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Copper bactericides are the primary tool. Use resistant varieties and start with disease-free transplants.",
            "organic_treatments": [
                "Copper hydroxide spray every 5-7 days during wet weather",
                "Bordeaux mixture as a protectant",
                "Actigard (acibenzolar-S-methyl) as a plant defense activator"
            ],
            "chemical_treatments": [
                "Copper + Mancozeb tank mix — standard recommendation",
                "Oxytetracycline — antibiotic option, tank mix with copper",
                "Bacillus amyloliquefaciens (Double Nickel) biological option",
                "Kasugamycin — newer antibiotic bactericide"
            ],
            "prevention": [
                "Use certified disease-free seed and transplants",
                "Plant resistant varieties (Aristotle, Paladin series)",
                "Use drip irrigation to keep foliage dry",
                "Rotate pepper fields on 3-year cycle",
                "Destroy crop residue after harvest"
            ]
        }
    },
    "pepper-bell-healthy": {
        "name": "Healthy Bell Pepper",
        "slug": "pepper-bell-healthy",
        "plant_type": "Bell Pepper",
        "description": "The bell pepper plant shows no signs of disease.",
        "symptoms": [],
        "severity": "none",
        "urgency": "none",
        "treatment": {
            "description": "No treatment needed.",
            "organic_treatments": [],
            "chemical_treatments": [],
            "prevention": [
                "Maintain consistent moisture to prevent blossom end rot",
                "Scout weekly for aphids and thrips which transmit viruses",
                "Apply copper preventively before rainy periods"
            ]
        }
    },
    "potato-early-blight": {
        "name": "Potato Early Blight",
        "slug": "potato-early-blight",
        "plant_type": "Potato",
        "description": "Early blight is caused by Alternaria solani. It primarily affects older leaves and can cause significant defoliation, reducing tuber yield and quality.",
        "symptoms": [
            "Dark brown to black circular lesions with concentric rings (target board pattern)",
            "Yellow halo surrounding lesions",
            "Lesions first appear on older, lower leaves",
            "Severe infection causes premature defoliation",
            "Tubers may show dark, sunken lesions with corky texture"
        ],
        "severity": "medium",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Early blight is favored by stressed plants. Fungicides and good crop management are key.",
            "organic_treatments": [
                "Copper-based fungicide (Kocide, Champ) applied every 7-10 days",
                "Chlorothalonil + copper tank mix",
                "Bacillus subtilis (Serenade) biological fungicide",
                "Neem oil spray as supplemental treatment"
            ],
            "chemical_treatments": [
                "Chlorothalonil — broad-spectrum protectant, apply before symptoms",
                "Azoxystrobin (Quadris) — systemic, apply at first symptoms",
                "Difenoconazole (Revus Top) — excellent systemic DMI",
                "Boscalid + Pyraclostrobin (Pristine) — SDHI + strobilurin combination"
            ],
            "prevention": [
                "Use certified disease-free seed potatoes",
                "Avoid water stress which predisposes plants to early blight",
                "Apply starter fertilizer to boost plant vigor",
                "Practice 3-year crop rotation with non-solanaceous crops",
                "Hill plants to bury lower infected foliage"
            ]
        }
    },
    "potato-late-blight": {
        "name": "Potato Late Blight",
        "slug": "potato-late-blight",
        "plant_type": "Potato",
        "description": "Late blight, caused by Phytophthora infestans, is the disease that caused the Irish Potato Famine. It can destroy entire fields in days under cool, wet conditions.",
        "symptoms": [
            "Water-soaked, pale green to brown lesions on leaf margins and tips",
            "White cottony growth (sporangiophores) on underside of lesions in humid conditions",
            "Dark brown lesions with greasy appearance spread rapidly",
            "Stems develop dark brown lesions and collapse",
            "Tubers show brown rot with a granular, firm texture"
        ],
        "severity": "critical",
        "urgency": "treat_immediately",
        "treatment": {
            "description": "Late blight is an emergency — act immediately. Once symptoms appear widely, the crop may be lost. Haulm destruction may be necessary.",
            "organic_treatments": [
                "Copper hydroxide — apply immediately and every 5-7 days",
                "Bordeaux mixture — classic copper fungicide, apply preventively",
                "Phosphorous acid products (not true organic but allowed in some systems)"
            ],
            "chemical_treatments": [
                "Mefenoxam (Ridomil) — systemic oomycete-specific fungicide",
                "Propamocarb (Previcur) — systemic oomycide",
                "Dimethomorph (Forum) — translaminar activity",
                "Mandipropamid (Revus) + Chlorothalonil — excellent combination",
                "Fluopicolide + Propamocarb (Infinito) — emergency use for severe infections"
            ],
            "prevention": [
                "Plant certified disease-free seed tubers",
                "Plant resistant varieties (Sarpo Mira, Defender, Stirling)",
                "Monitor Blight Watch / BlightCast forecast services",
                "Apply protectant fungicide before forecast infection periods",
                "Ensure good soil drainage to limit tuber infection"
            ]
        }
    },
    "potato-healthy": {
        "name": "Healthy Potato",
        "slug": "potato-healthy",
        "plant_type": "Potato",
        "description": "The potato plant shows no signs of disease.",
        "symptoms": [],
        "severity": "none",
        "urgency": "none",
        "treatment": {
            "description": "No treatment needed.",
            "organic_treatments": [],
            "chemical_treatments": [],
            "prevention": [
                "Begin prophylactic copper sprays before periods of wet weather",
                "Monitor blight forecasting services daily during summer",
                "Scout fields twice weekly for early symptoms"
            ]
        }
    },
    "raspberry-healthy": {
        "name": "Healthy Raspberry",
        "slug": "raspberry-healthy",
        "plant_type": "Raspberry",
        "description": "The raspberry plant shows no signs of disease.",
        "symptoms": [],
        "severity": "none",
        "urgency": "none",
        "treatment": {
            "description": "No treatment needed.",
            "organic_treatments": [],
            "chemical_treatments": [],
            "prevention": [
                "Prune out old canes after harvest to reduce disease pressure",
                "Improve air circulation to reduce gray mold risk",
                "Maintain soil pH at 5.5-6.5"
            ]
        }
    },
    "soybean-healthy": {
        "name": "Healthy Soybean",
        "slug": "soybean-healthy",
        "plant_type": "Soybean",
        "description": "The soybean plant shows no signs of disease.",
        "symptoms": [],
        "severity": "none",
        "urgency": "none",
        "treatment": {
            "description": "No treatment needed.",
            "organic_treatments": [],
            "chemical_treatments": [],
            "prevention": [
                "Scout fields regularly for white mold and sudden death syndrome",
                "Use fungicide seed treatments for early season protection",
                "Practice crop rotation with corn"
            ]
        }
    },
    "squash-powdery-mildew": {
        "name": "Squash Powdery Mildew",
        "slug": "squash-powdery-mildew",
        "plant_type": "Squash",
        "description": "Powdery mildew on squash is caused by Podosphaera xanthii. It is one of the most common and recognizable vegetable diseases, covering leaves in white powder.",
        "symptoms": [
            "Circular white powdery spots on upper leaf surfaces",
            "Spots spread to cover entire leaf surface",
            "Infected leaves yellow and dry out",
            "Stems and petioles may also show white powdery growth",
            "Fruit quality decreases as plants defoliate"
        ],
        "severity": "medium",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Powdery mildew on squash responds well to both organic and chemical fungicides. Early intervention is key.",
            "organic_treatments": [
                "Potassium bicarbonate spray (1 tbsp per quart)",
                "Neem oil spray every 7 days",
                "Baking soda + horticultural oil spray",
                "Milk spray (40% milk, 60% water) — proven effective in studies",
                "Sulfur-based fungicide"
            ],
            "chemical_treatments": [
                "Myclobutanil (Rally) — systemic DMI fungicide",
                "Trifloxystrobin (Flint) — strobilurin fungicide",
                "Tebuconazole — apply at first symptoms",
                "Quinoxyfen — preventive-focused systemic"
            ],
            "prevention": [
                "Plant resistant squash varieties",
                "Space plants widely for airflow",
                "Avoid overhead irrigation",
                "Remove infected leaves promptly and destroy",
                "Plant early to avoid peak summer conditions favoring disease"
            ]
        }
    },
    "strawberry-leaf-scorch": {
        "name": "Strawberry Leaf Scorch",
        "slug": "strawberry-leaf-scorch",
        "plant_type": "Strawberry",
        "description": "Leaf scorch is caused by Diplocarpon earlianum. It causes purple spots on leaves that coalesce, giving a scorched appearance, and reduces plant vigor.",
        "symptoms": [
            "Small, purple to red circular spots on upper leaf surface",
            "Spots enlarge and centers turn brown while margins stay purple/red",
            "Lesions may coalesce giving leaves a scorched, blighted appearance",
            "Severe infections cause leaf petiole lesions and early leaf death",
            "Reduced runner and fruit production"
        ],
        "severity": "medium",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Leaf scorch is managed with fungicide programs and good cultural practices.",
            "organic_treatments": [
                "Copper hydroxide spray early spring and after renovation",
                "Captan — apply at 7-10 day intervals during wet periods",
                "Bordeaux mixture as a protectant spray"
            ],
            "chemical_treatments": [
                "Myclobutanil — apply from early spring through harvest",
                "Boscalid + Pyraclostrobin (Pristine) — excellent broad-spectrum",
                "Captan — cost-effective protectant",
                "Azoxystrobin — apply early season for systemic protection"
            ],
            "prevention": [
                "Renovate beds after harvest to remove old diseased foliage",
                "Plant disease-free certified plants",
                "Improve drainage in planting area",
                "Avoid overhead irrigation; use drip systems"
            ]
        }
    },
    "strawberry-healthy": {
        "name": "Healthy Strawberry",
        "slug": "strawberry-healthy",
        "plant_type": "Strawberry",
        "description": "The strawberry plant shows no signs of disease.",
        "symptoms": [],
        "severity": "none",
        "urgency": "none",
        "treatment": {
            "description": "No treatment needed.",
            "organic_treatments": [],
            "chemical_treatments": [],
            "prevention": [
                "Mulch with straw to keep fruit off soil and reduce splash",
                "Monitor for Botrytis during bloom and fruiting",
                "Replace beds every 3-4 years"
            ]
        }
    },
    "tomato-bacterial-spot": {
        "name": "Tomato Bacterial Spot",
        "slug": "tomato-bacterial-spot",
        "plant_type": "Tomato",
        "description": "Bacterial spot of tomato is caused by Xanthomonas species. It affects leaves, stems, and fruit, causing severe defoliation and fruit blemishes.",
        "symptoms": [
            "Small, water-soaked spots on leaves that become brown and necrotic",
            "Spots have yellow halos and may fall out (shot-hole)",
            "Fruit shows small, raised, white spots that become brown and rough",
            "Severe defoliation exposing fruit to sunscald",
            "Dark streaks on stems in severe cases"
        ],
        "severity": "high",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Copper bactericides remain the main tool. Resistance to copper is increasing in some areas, requiring antibiotic rotation.",
            "organic_treatments": [
                "Fixed copper hydroxide spray every 5-7 days in wet weather",
                "Copper + Mancozeb tank mix for enhanced protection",
                "Actigard (SAR inducer) — plant defense activator"
            ],
            "chemical_treatments": [
                "Copper octanoate — effective and lower phytotoxicity risk",
                "Oxytetracycline (Mycoshield) — antibiotic option when copper fails",
                "Famoxadone + Cymoxanil (Tanos) — dual-mode action",
                "Kasugamycin — newer antibiotic for resistant strains"
            ],
            "prevention": [
                "Use certified disease-free seed or transplants",
                "Plant resistant varieties (Sophya, Shanty)",
                "Use drip irrigation to keep foliage dry",
                "Rotate tomatoes every 3 years",
                "Disinfect stakes and cages between seasons"
            ]
        }
    },
    "tomato-early-blight": {
        "name": "Tomato Early Blight",
        "slug": "tomato-early-blight",
        "plant_type": "Tomato",
        "description": "Early blight of tomato caused by Alternaria linariae (formerly A. solani) causes characteristic target-spot lesions, primarily on older leaves.",
        "symptoms": [
            "Dark brown target-like lesions with concentric rings on older leaves",
            "Yellow halo surrounds each lesion",
            "Lesions start on lower leaves and progress upward",
            "Severe infection causes complete defoliation",
            "Stem lesions at soil line (collar rot in seedlings)"
        ],
        "severity": "medium",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Early blight is manageable with regular fungicide applications and good cultural practices.",
            "organic_treatments": [
                "Copper-based fungicide every 7 days during wet weather",
                "Chlorothalonil — effective broad-spectrum protectant",
                "Bacillus subtilis (Serenade) — biological option",
                "Neem oil spray as a preventive"
            ],
            "chemical_treatments": [
                "Chlorothalonil — apply preventively from transplanting",
                "Azoxystrobin (Quadris) — systemic, apply at first symptoms",
                "Boscalid + Pyraclostrobin (Pristine) — dual-mode systemic",
                "Difenoconazole (Score) — DMI fungicide with good efficacy"
            ],
            "prevention": [
                "Mulch to prevent spore splash from soil",
                "Remove lower infected leaves as disease progresses upward",
                "Plant in well-drained locations with full sun",
                "Apply starter fertilizer to reduce plant stress",
                "Stake or cage plants to improve airflow"
            ]
        }
    },
    "tomato-late-blight": {
        "name": "Tomato Late Blight",
        "slug": "tomato-late-blight",
        "plant_type": "Tomato",
        "description": "Late blight caused by Phytophthora infestans can devastate tomato crops in days. It spreads rapidly under cool, wet conditions and requires immediate action.",
        "symptoms": [
            "Greasy, water-soaked lesions on leaves that turn dark brown",
            "White mold on undersides of infected leaves in humid conditions",
            "Firm, dark brown rot on fruit",
            "Dark brown lesions on stems and petioles",
            "Infected plants have a distinctive 'wet' odor"
        ],
        "severity": "critical",
        "urgency": "treat_immediately",
        "treatment": {
            "description": "Emergency action required. Late blight spreads extremely fast. Apply fungicides immediately and remove severely infected tissue.",
            "organic_treatments": [
                "Copper hydroxide — apply immediately, repeat every 5-7 days",
                "Bordeaux mixture — classic protectant, apply preventively",
                "Phosphorous acid (Fosphite) — systemic, limits to some certifications"
            ],
            "chemical_treatments": [
                "Mefenoxam (Ridomil Gold) — systemic oomycide",
                "Mandipropamid (Revus) — apply at first signs, most effective",
                "Fluopicolide + Propamocarb (Infinito) — for severe outbreaks",
                "Chlorothalonil + Mefenoxam — combination for broad protection",
                "Cyazofamid (Ranman) — alternative chemistry for resistance management"
            ],
            "prevention": [
                "Monitor BlightCast or ipmPIPE for regional outbreak alerts",
                "Start copper sprays before conditions favor infection",
                "Destroy severely infected plants by bagging and disposing (not composting)",
                "Remove volunteer tomato and potato plants",
                "Plant resistant varieties where available"
            ]
        }
    },
    "tomato-leaf-mold": {
        "name": "Tomato Leaf Mold",
        "slug": "tomato-leaf-mold",
        "plant_type": "Tomato",
        "description": "Leaf mold is caused by Passalora fulva (formerly Cladosporium fulvum). It is primarily a greenhouse disease but occurs outdoors in humid areas.",
        "symptoms": [
            "Pale green to yellow spots on upper leaf surfaces",
            "Olive-green to brown velvety mold on lower leaf surfaces",
            "Infected leaves curl upward and dry out",
            "Blossoms and young fruit may become infected",
            "Severe infections cause complete defoliation"
        ],
        "severity": "medium",
        "urgency": "treat_soon",
        "treatment": {
            "description": "In greenhouses, increase ventilation and reduce humidity. Outdoor cases respond to standard fungicide programs.",
            "organic_treatments": [
                "Copper-based fungicide applications",
                "Sulfur dust in dry conditions",
                "Increase ventilation to reduce leaf wetness"
            ],
            "chemical_treatments": [
                "Chlorothalonil — apply on 7-10 day schedule",
                "Mancozeb — broad-spectrum protectant",
                "Tebuconazole — systemic DMI fungicide",
                "Fenhexamid (Elevate) — particularly effective for leaf mold"
            ],
            "prevention": [
                "Use resistant varieties for greenhouse production",
                "Reduce humidity below 85% in greenhouse",
                "Improve air circulation with fans and spacing",
                "Avoid wetting foliage when watering"
            ]
        }
    },
    "tomato-septoria-leaf-spot": {
        "name": "Tomato Septoria Leaf Spot",
        "slug": "tomato-septoria-leaf-spot",
        "plant_type": "Tomato",
        "description": "Septoria leaf spot, caused by Septoria lycopersici, is one of the most destructive foliar diseases of tomato. It spreads rapidly from the ground up in wet conditions.",
        "symptoms": [
            "Numerous small circular spots with dark brown margins and tan centers",
            "Tiny dark pycnidia (spore-producing bodies) visible in spot centers",
            "First appears on lower, oldest leaves",
            "Progresses rapidly upward through canopy",
            "Infected leaves yellow and drop, exposing fruit to sunscald"
        ],
        "severity": "high",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Septoria leaf spot spreads explosively in wet weather. Begin fungicide program at planting and maintain consistently.",
            "organic_treatments": [
                "Copper hydroxide spray at 7-day intervals",
                "Chlorothalonil — not OMRI-listed but widely used",
                "Bacillus subtilis (Serenade Opti) — biological option"
            ],
            "chemical_treatments": [
                "Chlorothalonil — most commonly used, apply preventively",
                "Mancozeb — effective protectant for early season",
                "Azoxystrobin — systemic for established infections",
                "Boscalid (Endura) — SDHI with good Septoria activity"
            ],
            "prevention": [
                "Stake plants to improve airflow",
                "Mulch heavily to prevent soil splash",
                "Remove infected lower leaves as soon as noticed",
                "Rotate with non-solanaceous crops for 3+ years",
                "Start spray program at transplanting, don't wait for symptoms"
            ]
        }
    },
    "tomato-spider-mites": {
        "name": "Tomato Spider Mites (Two-spotted Spider Mite)",
        "slug": "tomato-spider-mites",
        "plant_type": "Tomato",
        "description": "Two-spotted spider mites (Tetranychus urticae) are tiny arachnids that feed on leaf undersides. They thrive in hot, dry conditions and reproduce explosively.",
        "symptoms": [
            "Fine stippling (tiny yellow dots) on upper leaf surfaces",
            "Leaves turn yellow, bronze, then brown and dry out",
            "Fine webbing visible on undersides of leaves and between leaves",
            "Tiny moving dots visible under magnification on leaf undersides",
            "Severe infestations cause rapid defoliation"
        ],
        "severity": "high",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Spider mites are not insects — insecticides are generally ineffective. Use miticides and biological control. Act fast as populations double every 5-7 days in hot weather.",
            "organic_treatments": [
                "Strong water spray to knock mites off plants (morning, allow to dry)",
                "Insecticidal soap spray (2% concentration) targeting leaf undersides",
                "Neem oil spray every 5-7 days",
                "Spinosad — effective against mites in some formulations",
                "Predatory mites (Phytoseiulus persimilis) — biological control"
            ],
            "chemical_treatments": [
                "Abamectin (Avid) — most effective miticide for severe infestations",
                "Spiromesifen (Oberon) — lipid biosynthesis inhibitor for all life stages",
                "Bifenazate (Acramite) — selective miticide with fast knockdown",
                "Hexythiazox (Savey) — effective against eggs and immatures"
            ],
            "prevention": [
                "Avoid water stress — drought-stressed plants are most susceptible",
                "Avoid broad-spectrum insecticides that kill beneficial predators",
                "Maintain proper irrigation schedule",
                "Monitor undersides of leaves weekly in hot, dry weather",
                "Introduce predatory mites preventively in greenhouses"
            ]
        }
    },
    "tomato-target-spot": {
        "name": "Tomato Target Spot",
        "slug": "tomato-target-spot",
        "plant_type": "Tomato",
        "description": "Target spot, caused by Corynespora cassiicola, produces distinctive target-like lesions on leaves and fruit. It is increasingly important in both field and greenhouse tomato production.",
        "symptoms": [
            "Brown circular lesions with concentric rings (bull's-eye/target pattern)",
            "Lesions on fruit are sunken and may show concentric rings",
            "Yellow halos around older lesions",
            "Defoliation in severe infections",
            "Stem lesions and petiole infections"
        ],
        "severity": "medium",
        "urgency": "treat_soon",
        "treatment": {
            "description": "Target spot control requires the same fungicide program as early blight. Rotate between chemical classes to prevent resistance.",
            "organic_treatments": [
                "Copper-based fungicide applications every 7 days",
                "Chlorothalonil as a broad-spectrum contact fungicide"
            ],
            "chemical_treatments": [
                "Boscalid + Pyraclostrobin (Pristine) — very effective combination",
                "Azoxystrobin + Difenoconazole (Quadris Top) — dual-mode systemic",
                "Fluopyram (Luna Privilege) — SDHI fungicide",
                "Fluxapyroxad (Merivon) — newer SDHI with excellent efficacy"
            ],
            "prevention": [
                "Plant certified disease-free transplants",
                "Avoid overhead irrigation",
                "Remove infected plant debris after harvest",
                "Ensure good airflow through plant training and pruning"
            ]
        }
    },
    "tomato-yellow-leaf-curl-virus": {
        "name": "Tomato Yellow Leaf Curl Virus",
        "slug": "tomato-yellow-leaf-curl-virus",
        "plant_type": "Tomato",
        "description": "TYLCV is one of the most devastating tomato viruses worldwide. It is transmitted exclusively by the silverleaf whitefly (Bemisia tabaci) and can cause complete crop loss.",
        "symptoms": [
            "Severe upward curling and cupping of leaves",
            "Yellowing of leaf margins and interveinal areas",
            "Stunting and bushy appearance due to shortened internodes",
            "Flowers drop without setting fruit",
            "Severely infected plants produce no marketable fruit"
        ],
        "severity": "critical",
        "urgency": "treat_immediately",
        "treatment": {
            "description": "There is no cure once a plant is infected. Focus on whitefly control and removing infected plants. Resistant varieties are the best management tool.",
            "organic_treatments": [
                "Insecticidal soap or neem oil to reduce whitefly populations",
                "Yellow sticky traps to monitor and reduce whitefly adults",
                "Reflective mulches to repel whiteflies",
                "Remove and destroy infected plants immediately"
            ],
            "chemical_treatments": [
                "Imidacloprid soil drench at transplanting — systemic whitefly control",
                "Thiamethoxam (Actara) — neonicotinoid for whitefly adults",
                "Spiromesifen (Oberon) — for whitefly nymphs on undersides",
                "Pyriproxyfen (Knack) — insect growth regulator, sterilizes adult whiteflies"
            ],
            "prevention": [
                "Plant TYLCV-resistant varieties (Shanty, Tylka, Hazera series)",
                "Use insect-proof netting in greenhouse production",
                "Apply imidacloprid to transplants before field establishment",
                "Scout daily for whitefly adults — early detection is critical",
                "Establish a 200-meter buffer zone from other solanaceous crops"
            ]
        }
    },
    "tomato-mosaic-virus": {
        "name": "Tomato Mosaic Virus",
        "slug": "tomato-mosaic-virus",
        "plant_type": "Tomato",
        "description": "Tomato mosaic virus (ToMV) is a highly stable tobamovirus that spreads through contaminated tools, hands, and plant contact. It can persist in soil and plant debris for years.",
        "symptoms": [
            "Mosaic pattern of light and dark green on leaves",
            "Leaf distortion, curling, and puckering",
            "Stunted, bushy plant growth",
            "Fruit shows internal browning ('internal browning' or 'bronze top')",
            "Yellow blotches on fruit in some strains"
        ],
        "severity": "high",
        "urgency": "treat_immediately",
        "treatment": {
            "description": "There is no cure for viral infections. Remove infected plants and implement strict sanitation protocols.",
            "organic_treatments": [
                "Remove and destroy all infected plants immediately",
                "Skim milk spray to inactivate virus on tools and hands",
                "Disinfect all tools with 10% bleach between plants"
            ],
            "chemical_treatments": [
                "No curative chemical treatments available",
                "Acibenzolar-S-methyl (Actigard) — SAR inducer may slow spread",
                "Copper hydroxide — reduces secondary bacterial infections"
            ],
            "prevention": [
                "Use virus-free certified seed",
                "Plant TMV-resistant varieties (all modern hybrids carry Tm genes)",
                "Wash hands thoroughly with soap before handling plants",
                "Disinfect all tools with 1% bleach or 70% alcohol",
                "Do not smoke near tomato plants (tobacco contains ToMV)",
                "Remove and bag infected plants — do not compost"
            ]
        }
    },
    "tomato-healthy": {
        "name": "Healthy Tomato",
        "slug": "tomato-healthy",
        "plant_type": "Tomato",
        "description": "The tomato plant shows no signs of disease and appears to be in excellent health.",
        "symptoms": [],
        "severity": "none",
        "urgency": "none",
        "treatment": {
            "description": "No treatment needed. Continue your current management program.",
            "organic_treatments": [],
            "chemical_treatments": [],
            "prevention": [
                "Begin preventive copper sprays at canopy closure",
                "Maintain consistent soil moisture to prevent blossom end rot",
                "Scout weekly for early disease and pest signs",
                "Stake or cage to improve airflow and reduce ground splash"
            ]
        }
    }
}

CLASS_NAMES = [
    "apple-apple-scab",
    "apple-black-rot",
    "apple-cedar-apple-rust",
    "apple-healthy",
    "blueberry-healthy",
    "cherry-powdery-mildew",
    "cherry-healthy",
    "corn-cercospora-leaf-spot",
    "corn-common-rust",
    "corn-northern-leaf-blight",
    "corn-healthy",
    "grape-black-rot",
    "grape-esca",
    "grape-leaf-blight",
    "grape-healthy",
    "orange-haunglongbing",
    "peach-bacterial-spot",
    "peach-healthy",
    "pepper-bell-bacterial-spot",
    "pepper-bell-healthy",
    "potato-early-blight",
    "potato-late-blight",
    "potato-healthy",
    "raspberry-healthy",
    "soybean-healthy",
    "squash-powdery-mildew",
    "strawberry-leaf-scorch",
    "strawberry-healthy",
    "tomato-bacterial-spot",
    "tomato-early-blight",
    "tomato-late-blight",
    "tomato-leaf-mold",
    "tomato-septoria-leaf-spot",
    "tomato-spider-mites",
    "tomato-target-spot",
    "tomato-yellow-leaf-curl-virus",
    "tomato-mosaic-virus",
    "tomato-healthy",
]
