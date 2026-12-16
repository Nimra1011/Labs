## Task 2: Thinking Questions

**1. `sensor_features[:, 0]` ka kya matlab hai?**
Iska matlab hai: saari rows lo aur sirf column 0 do. Yani saari
observations ki temperature values. Result ek 1D array hai, shape `(4,)`.

**2. `[:, 1]` aur `[:, 1:2]` mein kya farq hai?**
Dono humidity column dete hain, lekin shape alag hoti hai.
- `[:, 1]` ki shape `(4,)` hai. Yeh sirf numbers ki ek seedhi line hai.
- `[:, 1:2]` ki shape `(4, 1)` hai. Yeh 2D column hai, har value apni row mein.
Single number dene se axis hat jata hai, slice dene se axis rehta hai.

**3. ML function ko `(4, 1)` kyun chahiye, `(4,)` kyun nahi?**
ML functions input ko `(samples, features)` shape mein expect karte hain.
`(4, 1)` ka matlab hai 4 samples aur 1 feature, jo bilkul saaf hai.
`(4,)` mein features wala axis nahi hota, is liye pata nahi chalta ke
yeh 4 samples hain ya 4 features. Is confusion se bachne ke liye
explicit 2D shape chahiye.



## Task 3: Views, Copies aur Accidental Mutation

**`b = a`, `b = a[:3]` aur `b = a[:3].copy()` mein farq**

**1. `b = a` (alias)**
Koi naya array nahi banta. Sirf ek ہی array ke do naam ho jate hain.
`b` aur `a` bilkul same array hain, isliye `b` mein koi bhi tabdeeli
`a` mein bhi nazar aati hai.

**2. `b = a[:3]` (view)**
Naya array object banta hai, lekin data `a` ka hi rehta hai. `b` sirf
`a` ke pehle 3 elements ko dekhne ka ek window hai. Agar `b[0]` badlein
to `a[0]` bhi badal jata hai.

**3. `b = a[:3].copy()` (independent copy)**
Data ki bilkul nayi copy banti hai. `b` aur `a` ka memory alag hai, isliye
`b` ko badalne se `a` par koi asar nahi hota.

**Mere code mein kya hua:**
- Part A: `readings_view[0] = 999` karne se `readings` bhi badal kar
  `[999, 20, 30, 40, 50]` ho gaya, kyunke slice view hai.
- Part B: `readings_copy[0] = 999` karne se `readings` same raha, kyunke
  copy independent hai.
- Part C: 2D slice `matrix[:2, :2]` bhi view tha, is liye original
  matrix badla. `.copy()` wale case mein original nahi badla.

**Engineering connection:**
Preprocessing mein agar galti se view ko badal diya jaye to raw data
badal jata hai. Is se pichle results aur experiments dobara reproduce
karna mushkil ho jata hai. Isliye jahan original data safe rakhna ho,
wahan `.copy()` use karna chahiye.


## Task 4: Thinking Questions

**1. Part A mein vectorization ne kis cheez ko replace kiya?**
Vectorization ne `for` loop ko replace kiya. List mein humein har
temperature ke liye alag se formula chalana parta tha. NumPy mein
ek hi line se poore array par formula lag gaya.

**2. Sahi dtype kyun zaroori hai?**
dtype batata hai ke array mein kis qism ki values hain. Galat dtype
se result galat aa sakta hai.
- `uint8` mein sirf 0 se 255 tak whole numbers aate hain.
- Agar value 255 se upar jaye to wo wapas 0 se shuru ho jati hai.
  Misaal: 250 + 10 = 4, 260 nahi.
- Decimal values (jaise 0.25) `uint8` mein nahi aa sakti.

Isliye scaling se pehle pixels ko float mein convert kiya.

**3. Kya NumPy har situation mein faster hota hai?**
Nahi. NumPy bade arrays par aksar faster hota hai, lekin:
- Bohat chhote data par farq nazar nahi aata.
- List se array banane mein bhi time lagta hai.
- Agar logic complicated ho (bohat si if-else conditions), to simple
  loop zyada saaf aur samajhne mein asaan hota hai.

Isliye hamesha speed ka sochna kaafi nahi, code ka saaf hona bhi zaroori hai.


## Task 5: Thinking Questions

**1. `features` (4, 3) aur `row_offsets` (4,) kyun add nahi hote?**

Broadcasting mein shapes ko right se left compare karte hain. Yahan
3 aur 4 aate hain. Yeh na barabar hain, na inmein se koi 1 hai. Isliye
NumPy error deta hai.

**2. `(4, 1)` banane se kya badla?**

`row_offsets` ab ek column ban gaya: har row ke liye ek offset. Ab
shapes `(4, 3)` aur `(4, 1)` hain. Right se: 3 aur 1 (1 hai, chalta
hai), phir 4 aur 4 (barabar). Isliye har row ko apna offset mil gaya
aur result ki shape `(4, 3)` aayi.

**3. `factors` rows par kyun broadcast hota hai?**

`features` (4, 3) aur `factors` (3,) hai. Right se 3 aur 3 barabar
hain, isliye `factors` har row par lag jata hai. Column 0 ko 1.0,
column 1 ko 0.01 aur column 2 ko 10.0 se multiply karta hai.

**4. axis=0 aur axis=1 mein farq?**

- `mean(axis=0)`: rows collapse hoti hain, har column ka result
  milta hai. Shape `(3,)`.
- `mean(axis=1)`: columns collapse hote hain, har row ka result
  milta hai. Shape `(4,)`.


## Task 6: Boolean Masks, Validation aur np.where()

**1. Valid scores kaise chhante?**

Maine ek Boolean mask banaya:
`(confidence_scores >= 0) & (confidence_scores <= 1)`

Mask `True/False` ka array hai. `True` matlab score valid hai. Isse
`confidence_scores[valid_mask]` karne par sirf valid scores milte hain.
Maine `and` ki jagah `&` use kiya aur har condition ke gird `()`
lagaye, kyunke array par `and` kaam nahi karta.

**2. Review labels kaise lagaye?**

`np.where(valid_scores < 0.80, "Review", "Accepted")`

Yeh har valid score par check karta hai. 0.80 se kam ho to "Review",
warna "Accepted". Maine yeh sirf valid scores par chalaya, taake
invalid values (jaise 1.20) galti se "Accepted" na ban jayein.

**3. Results (asli data par)**

- Valid scores: [0.94 0.79 0.88 0.63 0.81]
- Invalid count: 2
- Valid count: 5
- Mean valid confidence: 0.81
- Accepted: 3
- Review: 2
- Accepted share: 0.6 (60%)

**4. Boundary checks**

Test array: [0.0, 0.80, 1.0, -0.5, 1.5]

- 0.0 aur 1.0: valid (range inclusive hai).
- 0.80: "Accepted", kyunke rule `< 0.80` hai, `<=` nahi.
- -0.5 aur 1.5: invalid, filter ho gaye.

**5. Kyun zaroori hai?**

Boundary values par aksar logic ki galtiyan hoti hain (jaise `<` ki jagah
`<=`). Isliye in par alag se test kiya.


## Task 7: Feature Scaling aur Weighted Score

### Part A: Min-Max Scaling

**Kya kiya?**

Har column ko `0` se `1` ki range mein scale kiya:
`(x - column_min) / (column_max - column_min)`

- Column mins: `[10. 100. 5.]`
- Column maxs: `[40. 250. 5.]`
- Column spans: `[30. 150. 0.]`

NumPy broadcasting use ki: `feature_matrix` shape `(4, 3)` hai aur
`column_mins` shape `(3,)`, to har column apne min aur span se scale hua.
Koi loop nahi use kiya.

**Constant feature ko 0.0 kyun diya?**

Teesre feature ki saari values 5.0 hain, to uska min aur max barabar
hain aur span 0 hai. Formula mein 0 se divide karne par nan aata hai.
Isliye maine span 0 ho to usay 1 se badal diya (`safe_spans`). Numerator
`x - min` pehle se 0 hai, to `0 / 1 = 0.0` ho jata hai. Constant feature
mein koi variation nahi hota, is liye 0.0 ek safe, finite value hai.

**Checks:**

- Scaled shape `(4, 3)`, input jaisi.
- `np.isfinite(scaled_features).all()` ka natija `True`, yaani koi
  nan ya infinity nahi.

### Part B: Weighted Score

**Kya kiya?**

`features @ weights + bias` se har sample ka ek score nikala.

- Features shape: `(3, 2)`, weights shape: `(2,)`
- Weighted scores: `[2.1 2.9 3.7]`, shape `(3,)`

**`features * weights` aur `features @ weights` same kyun nahi?**

- `features * weights` element-wise hai. Har value apne weight se
  multiply hoti hai, lekin jama nahi hoti. Result shape `(3, 2)` rehti
  hai.
- `features @ weights` multiply karke har row ko jama bhi karta hai.
  Is se har sample ka ek hi number milta hai, shape `(3,)`.

Misaal (pehli row): `1.0 * 0.4 + 2.0 * 0.6 = 1.6`, phir bias `0.5`
jama karke `2.1`.

Yeh linear model ke ek hissay jaisi calculation hai, lekin yahan koi
model train nahi kiya gaya.

### Engineering Note

Jab scaling ML pipeline ka hissa banegi, to min aur span training data
se seekhne chahiye aur nayi observations par wohi use hone chahiye. Har
naye record ke liye alag se dobara calculate nahi karne chahiye.


## Task 8: Sensor Pipeline

**1. Har row observation aur har column feature kyun hai?**

Har row ek waqt ki poori reading hai (teeno cheezein ek sath napi gayi).
Har column ek hi qism ki cheez hai (temperature, humidity ya vibration).
Isliye shape (8, 3) ka matlab 8 observations aur 3 features hai. ML mein
bhi hamesha rows = samples, columns = features hote hain.

**2. Row validation ke liye ek combined mask kyun?**

Row tab valid hai jab teeno columns valid hon. Teen masks ko `&` se jod
kar ek mask banta hai, jo ek hi baar mein poori row ko rakhta ya hata
deta hai. Alag alag filter karne se rows aur columns ka match bigad sakta
hai.

**3. axis=0 aur broadcasting feature-wise calculation mein kaise madad
karte hain?**

`axis=0` rows ko collapse karta hai, to har column ka apna mean, min aur
max milta hai, shape (3,). Phir `readings - column_mins` mein shape (5, 3)
aur (3,) hai. Broadcasting (3,) ko har row par lagata hai, bina loop ke.

**4. Kaun se functions empty dataset reject karte hain, aur kyun?**

`summarize_features` aur `minmax_scale`. Khali data ka mean, min ya max
nikalna meaningless hai aur nan ya error deta hai. Saaf ValueError dene
se masla foran pakda jata hai.

**5. Raw array unchanged kyun rehna chahiye?**

Raw data asli record hai. Agar wo badal jaye to pichle results dobara
nahi nikal sakte aur experiments reproduce nahi hote. Mere functions
boolean indexing aur naye arrays se kaam karte hain, isliye raw array
safe rehta hai.

**6. Nayi sensor observation aane par production ML system ko kya
retain karna chahiye?**

Training data se seekhi hui scaling ki values: har feature ka min aur
span (ya max). Nayi observation ko usi min aur span se scale karna
chahiye, har record ke liye dobara calculate nahi karna chahiye. Valid
ranges ke rules bhi sath rakhne chahiye.

### Results

- Raw shape (8, 3), valid shape (5, 3), invalid rows 3
- Review flags: 3 True
- Feature means: [25.8 58.8 0.674]
- Scaled shape (5, 3)