<?php
/**
 * Template Name: Budżet Obywatelski (Gamefields)
 * Template Post Type: page
 *
 * Szablon podstrony B2G / Budżet Obywatelski dla motywu gamefields (v1.0.45+).
 * Lokalizacja w motywie: gamefields/templates/page-budzet-obywatelski.php
 * Wykorzystuje natywne style (gft.css / gft-standard.css) oraz dane z data/studio-shop.json.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

get_header();

// Odczyt bazy modeli z pliku data/studio-shop.json w motywie
$shop_json_path = get_template_directory() . '/data/studio-shop.json';
$raw_shop_data  = array();
if ( file_exists( $shop_json_path ) ) {
	$decoded = json_decode( file_get_contents( $shop_json_path ), true );
	if ( is_array( $decoded ) ) {
		$raw_shop_data = $decoded;
	}
}

// Bezpieczna mapa bazowych modeli i stawek z fallbackiem 1:1 do oficjalnego cennika Gamefields
$bo_models = array(
	array(
		'id'           => 'panna-cage-90',
		'code'         => 'GF-CT-005',
		'name'         => 'Panna Octa Cage 90',
		'dims'         => 'Ø ~6,0 m · banda 0,90 m',
		'area_m2'      => 28.3,
		'min_plot'     => '8,0 × 8,0 m',
		'base_net'     => 36000,
		'surface_net'  => 47400,
		'pattern_net'  => 49600,
		'audience'     => 'Młodsze dzieci (6–12 lat), skwery osiedlowe, dobra widoczność dla rodziców i opiekunów.',
		'badge'        => 'Najniższy budżet',
	),
	array(
		'id'           => 'panna-play',
		'code'         => 'GF-CT-002',
		'name'         => 'Panna Play',
		'dims'         => 'Ø ~6,0 m · banda do 1,52 m',
		'area_m2'      => 28.3,
		'min_plot'     => '8,0 × 8,0 m',
		'base_net'     => 40000,
		'surface_net'  => 51000,
		'pattern_net'  => 53200,
		'audience'     => 'Uniwersalna arena 1v1 dla szkół, parków i osiedli — ikoniczna forma z podwyższonymi łukami.',
		'badge'        => 'Najczęstszy wybór w BO',
	),
	array(
		'id'           => 'panna-ring',
		'code'         => 'GF-CT-001',
		'name'         => 'Panna Ring',
		'dims'         => 'Ø ~5,0 m · banda 1,00 m',
		'area_m2'      => 19.6,
		'min_plot'     => '7,0 × 7,0 m',
		'base_net'     => 40000,
		'surface_net'  => 47800,
		'pattern_net'  => 49400,
		'audience'     => 'Małe kieszonkowe skwery, podwórka kamienic i dziedzińce szkolne o ograniczonej powierzchni.',
		'badge'        => 'Najmniejszy obrys (Ø 5 m)',
	),
	array(
		'id'           => 'panna-octa',
		'code'         => 'GF-CT-008',
		'name'         => 'Panna Octa',
		'dims'         => 'Ośmiokąt 4,96 m · banda 1,22 m',
		'area_m2'      => 20.4,
		'min_plot'     => '7,0 × 7,0 m',
		'base_net'     => 49000,
		'surface_net'  => 60900,
		'pattern_net'  => 63300,
		'audience'     => 'Geometryczna forma ośmiokąta pod projekty parkowe i pasaże miejskie (wzorowane na realizacji w Kutnie).',
		'badge'        => 'Sprawdzone w gminach',
	),
	array(
		'id'           => 'panna-grid',
		'code'         => 'GF-CT-007',
		'name'         => 'Panna Grid',
		'dims'         => '6,21 × 4,65 m · banda 1,10 m',
		'area_m2'      => 28.9,
		'min_plot'     => '8,5 × 6,8 m',
		'base_net'     => 51000,
		'surface_net'  => 66500,
		'pattern_net'  => 69500,
		'audience'     => 'Prostokątna arena wpisująca się w istniejące prostokątne place asfaltowe lub nieużytki przy szkołach.',
		'badge'        => 'Prostokątny obrys',
	),
	array(
		'id'           => 'panna-cage-180',
		'code'         => 'GF-CT-006',
		'name'         => 'Panna Octa Cage 180',
		'dims'         => 'Ø ~6,0 m · banda 1,80 m',
		'area_m2'      => 28.3,
		'min_plot'     => '8,0 × 8,0 m',
		'base_net'     => 58000,
		'surface_net'  => 69400,
		'pattern_net'  => 71600,
		'audience'     => 'Lokalizacje bezpośrednio przy ulicy, parkingu lub placu zabaw — wysoka banda zatrzymuje piłkę w środku.',
		'badge'        => 'Bezpieczna przy ulicy',
	),
	array(
		'id'           => 'panna-court',
		'code'         => 'GF-CT-003',
		'name'         => 'Panna Court',
		'dims'         => '7,14 × 5,57 m · banda do 1,22 m',
		'area_m2'      => 39.8,
		'min_plot'     => '9,2 × 7,6 m',
		'base_net'     => 69000,
		'surface_net'  => 84700,
		'pattern_net'  => 87800,
		'audience'     => 'Większa przestrzeń do gry 1v1 i 2v2 dla starszej młodzieży oraz lokalnych rozgrywek dzielnicowych.',
		'badge'        => 'Format 1v1 i 2v2',
	),
	array(
		'id'           => 'street-arena-15',
		'code'         => 'GF-CT-004',
		'name'         => 'Street Arena 15',
		'dims'         => '15,0 × 10,0 m · pełny format 3 na 3',
		'area_m2'      => 150.0,
		'min_plot'     => '17,0 × 12,0 m',
		'base_net'     => 100000,
		'surface_net'  => 159300,
		'pattern_net'  => 171200,
		'audience'     => 'Duże projekty dzielnicowe i ogólnomiejskie — pełnowymiarowe boisko street football 3 na 3 z bandami.',
		'badge'        => 'Projekt dzielnicowy 3v3',
	),
);

$json_models = wp_json_encode( $bo_models, JSON_UNESCAPED_UNICODE );
?>

<style>
/* Izolowane style podstrony Budżet Obywatelski — spójne z gft.css i estetyką Studio Damiana Gawrycha */
.gf-bo-page {
	background-color: #F7F7F5;
	color: #141413;
	font-family: 'GHInter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
	padding-bottom: 96px;
}
.gf-bo-container {
	max-width: 1280px;
	margin: 0 auto;
	padding: 0 24px;
}
.gf-bo-eyebrow {
	display: inline-flex;
	align-items: center;
	gap: 8px;
	font-size: 12px;
	font-weight: 600;
	letter-spacing: 0.06em;
	text-transform: uppercase;
	color: #6B6B66;
	margin-bottom: 14px;
}
.gf-bo-eyebrow-dot {
	width: 7px;
	height: 7px;
	border-radius: 50%;
	background: #E53935;
}
.gf-bo-hero {
	padding: 56px 0 40px;
	border-bottom: 1px solid #E2E2DE;
}
.gf-bo-hero-grid {
	display: grid;
	grid-template-columns: 1.3fr 0.7fr;
	gap: 32px;
	align-items: end;
}
.gf-bo-title {
	font-size: clamp(32px, 4.4vw, 54px);
	line-height: 1.06;
	font-weight: 600;
	letter-spacing: -0.03em;
	margin: 0 0 18px;
	color: #141413;
}
.gf-bo-lead {
	font-size: 17px;
	line-height: 1.55;
	color: #4A4A46;
	max-width: 640px;
	margin: 0;
}
.gf-bo-hero-card {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 14px;
	padding: 22px 24px;
}
.gf-bo-hero-card-label {
	font-size: 12px;
	color: #6B6B66;
	text-transform: uppercase;
	letter-spacing: 0.05em;
	margin-bottom: 6px;
}
.gf-bo-hero-card-val {
	font-size: 24px;
	font-weight: 600;
	letter-spacing: -0.02em;
	margin-bottom: 8px;
}
.gf-bo-hero-card-sub {
	font-size: 13px;
	line-height: 1.45;
	color: #5A5A55;
	margin: 0;
}

/* Szybkie korzyści dla wnioskodawcy */
.gf-bo-pillars {
	display: grid;
	grid-template-columns: repeat(4, 1fr);
	gap: 16px;
	margin: 32px 0 48px;
}
.gf-bo-pillar {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 12px;
	padding: 20px;
}
.gf-bo-pillar-num {
	font-size: 12px;
	font-weight: 600;
	color: #E53935;
	margin-bottom: 8px;
}
.gf-bo-pillar h3 {
	font-size: 16px;
	font-weight: 600;
	margin: 0 0 6px;
	color: #141413;
}
.gf-bo-pillar p {
	font-size: 13.5px;
	line-height: 1.45;
	color: #5A5A55;
	margin: 0;
}

/* Główna sekcja: Kalkulator + Generator Wniosku */
.gf-bo-workspace {
	display: grid;
	grid-template-columns: 1fr 1.15fr;
	gap: 28px;
	align-items: start;
}
.gf-bo-panel {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 16px;
	padding: 28px;
}
.gf-bo-panel-header {
	display: flex;
	justify-content: space-between;
	align-items: flex-start;
	gap: 16px;
	padding-bottom: 18px;
	margin-bottom: 22px;
	border-bottom: 1px solid #ECECE8;
}
.gf-bo-panel-title {
	font-size: 21px;
	font-weight: 600;
	letter-spacing: -0.02em;
	margin: 0 0 4px;
}
.gf-bo-panel-sub {
	font-size: 13.5px;
	color: #6B6B66;
	margin: 0;
}

.gf-bo-field {
	margin-bottom: 18px;
}
.gf-bo-label {
	display: flex;
	justify-content: space-between;
	align-items: center;
	font-size: 13px;
	font-weight: 600;
	color: #141413;
	margin-bottom: 7px;
}
.gf-bo-label span {
	font-weight: 400;
	color: #6B6B66;
	font-size: 12px;
}
.gf-bo-input,
.gf-bo-select,
.gf-bo-textarea {
	width: 100%;
	background: #F7F7F5;
	border: 1px solid #D8D8D2;
	border-radius: 10px;
	padding: 11px 14px;
	font-size: 14px;
	color: #141413;
	font-family: inherit;
	box-sizing: border-box;
	transition: border-color 0.15s ease, background-color 0.15s ease;
}
.gf-bo-input:focus,
.gf-bo-select:focus,
.gf-bo-textarea:focus {
	outline: none;
	border-color: #141413;
	background: #FFFFFF;
}
.gf-bo-row-2 {
	display: grid;
	grid-template-columns: 1fr 1fr;
	gap: 14px;
}

/* Przełączniki opcji (Radio cards) */
.gf-bo-radio-group {
	display: grid;
	grid-template-columns: 1fr;
	gap: 8px;
}
.gf-bo-radio-card {
	display: flex;
	align-items: flex-start;
	gap: 10px;
	padding: 12px 14px;
	background: #F7F7F5;
	border: 1px solid #E2E2DE;
	border-radius: 10px;
	cursor: pointer;
	transition: all 0.15s ease;
}
.gf-bo-radio-card.is-active {
	background: #FFFFFF;
	border-color: #141413;
	box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
.gf-bo-radio-card input {
	margin-top: 3px;
	accent-color: #E53935;
}
.gf-bo-radio-title {
	font-size: 13.5px;
	font-weight: 600;
	color: #141413;
	display: block;
}
.gf-bo-radio-desc {
	font-size: 12px;
	color: #6B6B66;
	display: block;
	margin-top: 2px;
}

/* Checkboxy dodatków urzędowych */
.gf-bo-checks {
	display: grid;
	gap: 8px;
}
.gf-bo-check {
	display: flex;
	align-items: center;
	justify-content: space-between;
	gap: 10px;
	padding: 10px 12px;
	background: #F7F7F5;
	border: 1px solid #E2E2DE;
	border-radius: 9px;
	font-size: 13px;
	cursor: pointer;
}
.gf-bo-check-left {
	display: flex;
	align-items: center;
	gap: 9px;
}
.gf-bo-check input {
	accent-color: #E53935;
}
.gf-bo-check-price {
	font-weight: 600;
	color: #4A4A46;
	white-space: nowrap;
}

/* Podsumowanie budżetu */
.gf-bo-budget-box {
	background: #141413;
	color: #FFFFFF;
	border-radius: 12px;
	padding: 20px 22px;
	margin-top: 22px;
}
.gf-bo-budget-top {
	display: flex;
	justify-content: space-between;
	align-items: baseline;
	gap: 12px;
	margin-bottom: 8px;
}
.gf-bo-budget-label {
	font-size: 12.5px;
	text-transform: uppercase;
	letter-spacing: 0.05em;
	color: #B8B8B2;
}
.gf-bo-budget-gross {
	font-size: 30px;
	font-weight: 600;
	letter-spacing: -0.02em;
	color: #FFFFFF;
}
.gf-bo-budget-net {
	font-size: 13px;
	color: #A8A8A2;
	margin-bottom: 14px;
}
.gf-bo-budget-meta {
	display: grid;
	grid-template-columns: 1fr 1fr;
	gap: 10px;
	padding-top: 12px;
	border-top: 1px solid rgba(255,255,255,0.14);
	font-size: 12.5px;
	color: #D4D4CE;
}

/* Podgląd dokumentu wniosku (Prawa kolumna) */
.gf-bo-doc-sheet {
	background: #FAFAF8;
	border: 1px solid #DCDCD6;
	border-radius: 12px;
	padding: 24px;
	font-size: 13.5px;
	line-height: 1.58;
	color: #1E1E1C;
	background-image: linear-gradient(to right, rgba(0,0,0,0.025) 1px, transparent 1px),
	                  linear-gradient(to bottom, rgba(0,0,0,0.025) 1px, transparent 1px);
	background-size: 20px 20px;
}
.gf-bo-doc-section {
	background: rgba(255,255,255,0.92);
	border: 1px solid #E6E6E1;
	border-radius: 9px;
	padding: 14px 16px;
	margin-bottom: 12px;
}
.gf-bo-doc-section:last-child {
	margin-bottom: 0;
}
.gf-bo-doc-tag {
	display: inline-block;
	font-size: 11px;
	font-weight: 600;
	text-transform: uppercase;
	letter-spacing: 0.05em;
	color: #E53935;
	margin-bottom: 5px;
}
.gf-bo-doc-heading {
	font-size: 15px;
	font-weight: 600;
	margin: 0 0 6px;
	color: #141413;
}
.gf-bo-doc-text {
	margin: 0;
	white-space: pre-line;
	color: #2E2E2B;
}

/* Przyciski akcji */
.gf-bo-actions {
	display: flex;
	flex-wrap: wrap;
	gap: 10px;
	margin-top: 18px;
}
.gf-bo-btn-primary {
	background: #E53935;
	color: #FFFFFF;
	border: none;
	border-radius: 999px;
	padding: 12px 20px;
	font-size: 14px;
	font-weight: 600;
	cursor: pointer;
	display: inline-flex;
	align-items: center;
	gap: 8px;
	text-decoration: none;
	transition: background 0.15s ease;
}
.gf-bo-btn-primary:hover {
	background: #C62828;
	color: #FFFFFF;
}
.gf-bo-btn-secondary {
	background: #141413;
	color: #FFFFFF;
	border: none;
	border-radius: 999px;
	padding: 12px 20px;
	font-size: 14px;
	font-weight: 500;
	cursor: pointer;
	display: inline-flex;
	align-items: center;
	gap: 8px;
	text-decoration: none;
}
.gf-bo-btn-outline {
	background: #FFFFFF;
	color: #141413;
	border: 1px solid #D4D4CE;
	border-radius: 999px;
	padding: 11px 18px;
	font-size: 13.5px;
	font-weight: 500;
	cursor: pointer;
	display: inline-flex;
	align-items: center;
	gap: 6px;
	text-decoration: none;
}
.gf-bo-btn-outline:hover {
	border-color: #141413;
}

/* Sekcja sprawdzonych argumentów merytorycznych dla komisji */
.gf-bo-faq-section {
	margin-top: 56px;
	padding-top: 44px;
	border-top: 1px solid #E2E2DE;
}
.gf-bo-faq-grid {
	display: grid;
	grid-template-columns: repeat(3, 1fr);
	gap: 20px;
	margin-top: 24px;
}
.gf-bo-faq-card {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 14px;
	padding: 22px;
}
.gf-bo-faq-card h3 {
	font-size: 16px;
	font-weight: 600;
	margin: 0 0 8px;
}
.gf-bo-faq-card p {
	font-size: 13.5px;
	line-height: 1.52;
	color: #4A4A46;
	margin: 0;
}

@media (max-width: 980px) {
	.gf-bo-hero-grid,
	.gf-bo-workspace {
		grid-template-columns: 1fr;
	}
	.gf-bo-pillars {
		grid-template-columns: repeat(2, 1fr);
	}
	.gf-bo-faq-grid {
		grid-template-columns: 1fr;
	}
}
@media (max-width: 600px) {
	.gf-bo-pillars,
	.gf-bo-row-2,
	.gf-bo-budget-meta {
		grid-template-columns: 1fr;
	}
}
@media print {
	header, footer, .gf-bo-hero, .gf-bo-pillars, .gf-bo-config-col, .gf-bo-actions, .gf-bo-faq-section {
		display: none !important;
	}
	.gf-bo-page {
		background: #FFFFFF !important;
		padding: 0 !important;
	}
	.gf-bo-workspace {
		display: block !important;
	}
	.gf-bo-panel {
		border: none !important;
		padding: 0 !important;
	}
}
</style>

<main id="primary" class="gf-bo-page">
	<div class="gf-bo-container">

		<!-- HERO -->
		<section class="gf-bo-hero">
			<div class="gf-bo-hero-grid">
				<div>
					<div class="gf-bo-eyebrow">
						<span class="gf-bo-eyebrow-dot"></span>
						B2G · Budżet Obywatelski i Inicjatywy Lokalne
					</div>
					<h1 class="gf-bo-title">Złóż wniosek do Budżetu Obywatelskiego z gotowym kosztorysem.</h1>
					<p class="gf-bo-lead">
						Arena do panny lub street footballu 3 na 3 mieści się w typowym limicie projektów osiedlowych i lokalnych (65–140 tys. zł brutto), wymaga indywidualnego sprawdzenia formalności oraz kosztów utrzymania. Skonfiguruj zakres i skopiuj gotową treść wniosku.
					</p>
				</div>
				<div class="gf-bo-hero-card">
					<div class="gf-bo-hero-card-label">Sprawdzone w samorządach</div>
					<div class="gf-bo-hero-card-val">Od 44 280 zł brutto</div>
					<p class="gf-bo-hero-card-sub">
						Zrealizowane m.in. w Warszawie (Park Świętokrzyski pod PKiN), Kutnie (zamówienie Urzędu Miasta) oraz Krakowie. Pełna dokumentacja techniczna pod weryfikację wydziału inwestycji.
					</p>
				</div>
			</div>
		</section>

		<!-- 4 FILARY AKCEPTACJI URZĘDOWEJ -->
		<section class="gf-bo-pillars" aria-label="Dlaczego projekty Gamefields przechodzą weryfikację">
			<div class="gf-bo-pillar">
				<div class="gf-bo-pillar-num">01 / Formalności</div>
				<h3>Formalności do sprawdzenia</h3>
				<p>Wymagania formalne zależą od zakresu inwestycji i lokalizacji; należy je potwierdzić z właściwym urzędem.</p>
			</div>
			<div class="gf-bo-pillar">
				<div class="gf-bo-pillar-num">02 / Bezpieczeństwo</div>
				<h3>Bandy wokół gry</h3>
				<p>Bandy ograniczają wypadanie piłki. Zabezpieczenia otoczenia dobieramy do lokalizacji.</p>
			</div>
			<div class="gf-bo-pillar">
				<div class="gf-bo-pillar-num">03 / Ogólnodostępność</div>
				<h3>Utrzymanie obiektu</h3>
				<p>Brak siatek do przecinania, brak lin i ruchomych części. Konstrukcja cynkowana ogniowo i malowana proszkowo.</p>
			</div>
			<div class="gf-bo-pillar">
				<div class="gf-bo-pillar-num">04 / Rotacja graczy</div>
				<h3>20+ osób w godzinę</h3>
				<p>Szybkie mecze 1 na 1 (do 3 minut lub do „panny”) sprawiają, że z jednej areny korzysta kilkukrotnie więcej dzieci niż na zwykłym boisku.</p>
			</div>
		</section>

		<!-- KALKULATOR + GENERATOR TREŚCI WNIOSKU -->
		<section class="gf-bo-workspace">

			<!-- LEWA KOLUMNA: KONFIGURATOR KOSZTORYSU -->
			<div class="gf-bo-panel gf-bo-config-col">
				<div class="gf-bo-panel-header">
					<div>
						<h2 class="gf-bo-panel-title">1. Parametry Twojego projektu</h2>
						<p class="gf-bo-panel-sub">Wybierz model i zakres prac, aby wyliczyć bezpieczny budżet brutto do wniosku.</p>
					</div>
				</div>

				<div class="gf-bo-row-2">
					<div class="gf-bo-field">
						<label class="gf-bo-label" for="bo-city">Miasto / Dzielnica</label>
						<input type="text" id="bo-city" class="gf-bo-input" value="Warszawa — Mokotów" placeholder="np. Kraków — Podgórze">
					</div>
					<div class="gf-bo-field">
						<label class="gf-bo-label" for="bo-location">Proponowana lokalizacja <span>(park, szkoła, skwer)</span></label>
						<input type="text" id="bo-location" class="gf-bo-input" value="Skwer przy ul. Szkolnej (dz. ew. nieużytek zielony)" placeholder="np. Teren przy SP nr 12">
					</div>
				</div>

				<div class="gf-bo-field">
					<label class="gf-bo-label" for="bo-model">Model areny Gamefields</label>
					<select id="bo-model" class="gf-bo-select">
						<?php foreach ( $bo_models as $idx => $m ) : ?>
							<option value="<?php echo esc_attr( $m['id'] ); ?>" <?php selected( $idx, 1 ); ?>>
								<?php echo esc_html( $m['name'] . ' (' . $m['dims'] . ') — ' . $m['badge'] ); ?>
							</option>
						<?php endforeach; ?>
					</select>
				</div>

				<div class="gf-bo-field">
					<label class="gf-bo-label">Zakres nawierzchni i podbudowy</label>
					<div class="gf-bo-radio-group" id="bo-scope-group">
						<label class="gf-bo-radio-card">
							<input type="radio" name="bo_scope" value="base">
							<div>
								<span class="gf-bo-radio-title">Sama konstrukcja areny (na istniejący asfalt / kostkę / tartan)</span>
								<span class="gf-bo-radio-desc">Kotwienie do istniejącego, utwardzonego placu szkolnego lub osiedlowego.</span>
							</div>
						</label>
						<label class="gf-bo-radio-card">
							<input type="radio" name="bo_scope" value="surface">
							<div>
								<span class="gf-bo-radio-title">Arena + płyta betonowa 12 cm z podbudową i malowaniem jednolitym</span>
								<span class="gf-bo-radio-desc">Kompleksowa budowa na terenie zielonym (trawniku) z nawierzchnią sportową.</span>
							</div>
						</label>
						<label class="gf-bo-radio-card is-active">
							<input type="radio" name="bo_scope" value="pattern" checked>
							<div>
								<span class="gf-bo-radio-title">Arena + płyta betonowa + autorski wzór nawierzchni Gamefields</span>
								<span class="gf-bo-radio-desc">Najwyższa atrakcyjność wizualna w głosowaniu mieszkańców (np. wzór lokalny / Wycinanka).</span>
							</div>
						</label>
					</div>
				</div>

				<div class="gf-bo-field">
					<label class="gf-bo-label">Pozycje urzędowe w kosztorysie wniosku</label>
					<div class="gf-bo-checks">
						<label class="gf-bo-check">
							<span class="gf-bo-check-left">
								<input type="checkbox" id="bo-opt-install" checked>
								<span>Transport i profesjonalny montaż na miejscu</span>
							</span>
							<span class="gf-bo-check-price">+ 7 500 zł netto</span>
						</label>
						<label class="gf-bo-check">
							<span class="gf-bo-check-left">
								<input type="checkbox" id="bo-opt-docs" checked>
								<span>Dokumentacja projektowa / mapa do celów opiniowania + tabliczka BO</span>
							</span>
							<span class="gf-bo-check-price">+ 3 500 zł netto</span>
						</label>
						<label class="gf-bo-check">
							<span class="gf-bo-check-left">
								<input type="checkbox" id="bo-opt-reserve" checked>
								<span>Rezerwa kosztorysowa urzędu (+10% bufor na roboty ziemne/dojazd)</span>
							</span>
							<span class="gf-bo-check-price">+ 10%</span>
						</label>
					</div>
				</div>

				<div class="gf-bo-field">
					<label class="gf-bo-label" for="bo-goal">Główny cel społeczny projektu</label>
					<select id="bo-goal" class="gf-bo-select">
						<option value="youth">Aktywizacja dzieci i młodzieży bez ekranów (ogólnodostępny sport podwórkowy)</option>
						<option value="school">Wzbogacenie infrastruktury przyszkolnej i zajęć WF o nowoczesną arenę 1 na 1</option>
						<option value="revitalization">Rewitalizacja zaniedbanego skweru / placu w estetyczną strefę spotkań</option>
						<option value="safety">Bezpieczna gra w piłkę blisko ulicy i zabudowy mieszkaniowej (zamknięte bandy)</option>
					</select>
				</div>

				<!-- CZARNA KARTA PODSUMOWANIA BUDŻETU BRUTTO -->
				<div class="gf-bo-budget-box">
					<div class="gf-bo-budget-top">
						<span class="gf-bo-budget-label">Szacowany koszt brutto (do wpisania we wniosku)</span>
						<span class="gf-bo-budget-gross" id="bo-total-gross">78 966 zł</span>
					</div>
					<div class="gf-bo-budget-net" id="bo-total-net">
						Kwota netto: 64 200 zł · VAT 23%: 14 766 zł (zawiera bufor kosztorysowy)
					</div>
					<div class="gf-bo-budget-meta">
						<div>Wymagany plac: <strong id="bo-meta-plot">8,0 × 8,0 m</strong></div>
						<div>Wymiary areny: <strong id="bo-meta-dims">Ø ~6,0 m · do 1,52 m</strong></div>
					</div>
				</div>
			</div>

			<!-- PRAWA KOLUMNA: GOTOWY WNIOSEK DO SKOPIOWANIA -->
			<div class="gf-bo-panel">
				<div class="gf-bo-panel-header">
					<div>
						<h2 class="gf-bo-panel-title">2. Gotowy tekst wniosku do Budżetu Obywatelskiego</h2>
						<p class="gf-bo-panel-sub">Treść aktualizuje się automatycznie. Skopiuj i wklej do generatora miejskiego.</p>
					</div>
				</div>

				<div class="gf-bo-doc-sheet" id="bo-document-output">
					<div class="gf-bo-doc-section">
						<span class="gf-bo-doc-tag">Tytuł projektu</span>
						<h3 class="gf-bo-doc-heading" id="doc-title"></h3>
					</div>

					<div class="gf-bo-doc-section">
						<span class="gf-bo-doc-tag">Skrócony opis projektu (na listę do głosowania)</span>
						<p class="gf-bo-doc-text" id="doc-short"></p>
					</div>

					<div class="gf-bo-doc-section">
						<span class="gf-bo-doc-tag">Szczegółowy opis i zakres rzeczowy zadania</span>
						<p class="gf-bo-doc-text" id="doc-full"></p>
					</div>

					<div class="gf-bo-doc-section">
						<span class="gf-bo-doc-tag">Uzasadnienie potrzeby realizacji i ogólnodostępność</span>
						<p class="gf-bo-doc-text" id="doc-justification"></p>
					</div>

					<div class="gf-bo-doc-section">
						<span class="gf-bo-doc-tag">Szacunkowy kosztorys projektu (brutto)</span>
						<p class="gf-bo-doc-text" id="doc-cost-breakdown"></p>
					</div>
				</div>

				<div class="gf-bo-actions">
					<button type="button" class="gf-bo-btn-primary" id="bo-copy-btn">
						Kopiuj cały wniosek do schowka
					</button>
					<button type="button" class="gf-bo-btn-secondary" onclick="window.print()">
						Drukuj / Zapisz jako PDF
					</button>
					<a href="<?php echo esc_url( home_url( '/#planer' ) ); ?>" class="gf-bo-btn-outline">
						Sprawdź wymiary na placu
					</a>
					<a href="<?php echo esc_url( home_url( '/#kontakt' ) ); ?>" class="gf-bo-btn-outline">
						Wyślij zdjęcie działki do darmowej wyceny
					</a>
				</div>
			</div>

		</section>

		<!-- ARGUMENTY POD WERYFIKACJĘ URZĘDOWĄ -->
		<section class="gf-bo-faq-section">
			<div class="gf-bo-eyebrow">
				<span class="gf-bo-eyebrow-dot"></span>
				Wsparcie dla wnioskodawców i wydziałów inwestycji
			</div>
			<h2 class="gf-bo-panel-title" style="font-size: 26px;">Jak pomagamy przejść weryfikację formalną w urzędzie?</h2>
			<div class="gf-bo-faq-grid">
				<div class="gf-bo-faq-card">
					<h3>Bezpłatna weryfikacja działki ze zdjęcia</h3>
					<p>Przed złożeniem wniosku wyślij nam pinezkę z mapy lub zdjęcie wybranego skweru. W 1–2 dni robocze potwierdzimy, czy arena zmieści się ze strefą bezpieczeństwa i czy nie koliduje z drzewami lub uzbrojeniem terenu.</p>
				</div>
				<div class="gf-bo-faq-card">
					<h3>Karty techniczne i rzuty DWG dla urzędnika</h3>
					<p>Jeśli wydział architektury lub zarząd zieleni poprosi o doprecyzowanie parametrów (wysokość band, sposób kotwienia, nawierzchnia przepuszczalna lub akrylowa), przekazujemy gotowe karty katalogowe produktu.</p>
				</div>
				<div class="gf-bo-faq-card">
					<h3>Brak kosztów eksploatacyjnych w kolejnych latach</h3>
					<p>Urzędy często odrzucają projekty, które generują wysokie koszty utrzymania po oddaniu. Konstrukcje Gamefields nie mają siatek sznurkowych ani elementów wymagających sezonowej konserwacji.</p>
				</div>
			</div>
		</section>

	</div>
</main>

<script>
(function() {
	const models = <?php echo $json_models; ?>;
	const modelMap = {};
	models.forEach(m => { modelMap[m.id] = m; });

	const elCity = document.getElementById('bo-city');
	const elLocation = document.getElementById('bo-location');
	const elModel = document.getElementById('bo-model');
	const elGoal = document.getElementById('bo-goal');
	const elInstall = document.getElementById('bo-opt-install');
	const elDocs = document.getElementById('bo-opt-docs');
	const elReserve = document.getElementById('bo-opt-reserve');
	const scopeRadios = document.querySelectorAll('input[name="bo_scope"]');

	const fmt = (n) => Math.round(n).toLocaleString('pl-PL') + ' zł';

	const goalTexts = {
		youth: 'Projekt odpowiada na realny deficyt nowoczesnej, ogólnodostępnej infrastruktury do spontanicznej aktywności fizycznej dzieci i młodzieży. Gra w street football / pannę (1 na 1) nie wymaga zbierania 22-osobowych drużyn — wystarczy dwóch graczy i jedna piłka, a dynamiczne mecze trwające 2–3 minuty zapewniają wysoką rotację i integrację mieszkańców w każdym wieku.',
		school: 'Inwestycja uzupełni bazę sportową w rejonie placówki oświatowej o profesjonalną, całoroczną arenę do doskonalenia techniki piłkarskiej i koordynacji ruchowej. Z obiektu będą korzystać zarówno uczniowie w trakcie przerw i zajęć sportowych, jak i mieszkańcy okolicy w godzinach popołudniowych oraz w weekendy.',
		revitalization: 'Realizacja pozwoli przekształcić obecnie niewykorzystany fragment terenu w estetyczny, zaprojektowany z dbałością o detal punkt spotkań sąsiedzkich. Autorski wzór nawierzchni sportowej podnosi walory wizualne przestrzeni publicznej i sprawia, że obiekt pełni funkcję nowoczesnego placemakingu.',
		safety: 'Zastosowanie band ogranicza ryzyko wypadania piłek na pobliską jezdnię, ciąg pieszy lub miejsca postojowe. Dzięki temu dzieci i młodzież mogą bezpiecznie grać w piłkę nożną bezpośrednio w swojej okolicy, pod okiem rodziców i sąsiadów.'
	};

	function getSelectedScope() {
		let val = 'pattern';
		scopeRadios.forEach(r => {
			const card = r.closest('.gf-bo-radio-card');
			if (r.checked) {
				val = r.value;
				if (card) card.classList.add('is-active');
			} else {
				if (card) card.classList.remove('is-active');
			}
		});
		return val;
	}

	function updateBO() {
		const m = modelMap[elModel.value] || models[1];
		const scope = getSelectedScope();
		const city = elCity.value.trim() || 'Nasza Dzielnica';
		const loc = elLocation.value.trim() || 'teren ogólnodostępny wskazany we wniosku';

		let arenaNet = m.pattern_net;
		let scopeLabel = 'Arena wraz z płytą betonową 12 cm na podbudowie oraz sportową nawierzchnią malowaną w autorski wzór graficzny Gamefields';
		if (scope === 'base') {
			arenaNet = m.base_net;
			scopeLabel = 'Modułowa konstrukcja areny wraz z bramkami, zakotwiona do istniejącego utwardzonego podłoża';
		} else if (scope === 'surface') {
			arenaNet = m.surface_net;
			scopeLabel = 'Arena wraz z wykonaniem płyty betonowej 12 cm na podbudowie oraz jednokolorową nawierzchnią sportową z liniami gry';
		}

		const installNet = elInstall.checked ? 7500 : 0;
		const docsNet = elDocs.checked ? 3500 : 0;
		const subNet = arenaNet + installNet + docsNet;
		const reserveNet = elReserve.checked ? Math.round(subNet * 0.10) : 0;
		const totalNet = subNet + reserveNet;
		const vatAmount = Math.round(totalNet * 0.23);
		const totalGross = totalNet + vatAmount;

		// Aktualizacja karty budżetu
		document.getElementById('bo-total-gross').textContent = fmt(totalGross);
		document.getElementById('bo-total-net').textContent =
			'Kwota netto: ' + fmt(totalNet) + ' · VAT 23%: ' + fmt(vatAmount) +
			(elReserve.checked ? ' (zawiera 10% rezerwy kosztorysowej)' : '');
		document.getElementById('bo-meta-plot').textContent = m.min_plot;
		document.getElementById('bo-meta-dims').textContent = m.dims;

		// Generowanie sekcji wniosku
		document.getElementById('doc-title').textContent =
			'Street Football dla każdego — budowa ogólnodostępnej areny ' + m.name + ' (' + city + ')';

		document.getElementById('doc-short').textContent =
			'Projekt zakłada utworzenie nowoczesnej areny do piłki nożnej ulicznej (panna / 1 na 1) w lokalizacji: ' + loc + '. Zamknięta konstrukcja stalowa z bandami utrzymuje piłkę w polu gry, nie wymaga wymiany siatek i jest w pełni ogólnodostępna przez cały rok dla dzieci, młodzieży i dorosłych.';

		let fullText = 'Zakres zadania obejmuje dostawę oraz montaż modułowej areny sportowej ' + m.name + ' (' + m.code + ') o wymiarach ' + m.dims + ' w lokalizacji: ' + loc + '.\n\n';
		fullText += 'Specyfikacja techniczna i zakres prac:\n';
		fullText += '• ' + scopeLabel + '.\n';
		fullText += '• Konstrukcja stalowa zabezpieczona antykorozyjnie (cynkowanie ogniowe + malowanie proszkowe), wyposażona w zintegrowane bramki stalowe bez luźnych siatek sznurkowych.\n';
		fullText += '• Bezpieczne, gładkie wykończenie krawędzi oraz brak ostrych elementów wystających.\n';
		if (elDocs.checked) {
			fullText += '• Przygotowanie dokumentacji technicznej do zgłoszenia robót / opinii zarządcy terenu oraz montaż tabliczki informacyjnej Budżetu Obywatelskiego z regulaminem.\n';
		}
		fullText += '\nObiekt jest urządzeniem małej architektury sportowej (powierzchnia zabudowy ' + m.area_m2.toString().replace('.', ',') + ' m²), dla którego formalności należy potwierdzić z właściwym urzędem.';
		document.getElementById('doc-full').textContent = fullText;

		document.getElementById('doc-justification').textContent =
			goalTexts[elGoal.value] + '\n\nObiekt będzie ogólnodostępny i nieodpłatny dla wszystkich mieszkańców. Dzięki zastosowaniu pełnych stalowych paneli i bramek bez siatek sznurkowych, zakres i koszty przeglądów oraz utrzymania należy określić indywidualnie.';

		let costLines = [];
		costLines.push('1. ' + scopeLabel + ' (' + m.name + '): ' + fmt(Math.round(arenaNet * 1.23)) + ' brutto');
		if (elInstall.checked) {
			costLines.push('2. Transport specjalistyczny oraz montaż i kotwienie konstrukcji na miejscu: ' + fmt(Math.round(installNet * 1.23)) + ' brutto');
		}
		if (elDocs.checked) {
			costLines.push('3. Dokumentacja techniczna / uzgodnienia lokalizacyjne oraz tabliczka informacyjna BO: ' + fmt(Math.round(docsNet * 1.23)) + ' brutto');
		}
		if (elReserve.checked) {
			costLines.push('4. Rezerwa kosztorysowa na roboty przygotowawcze terenu (+10%): ' + fmt(Math.round(reserveNet * 1.23)) + ' brutto');
		}
		costLines.push('------------------------------------------------------------');
		costLines.push('ŁĄCZNY SZACOWANY KOSZT PROJEKTU: ' + fmt(totalGross) + ' brutto (w tym 23% VAT)');
		document.getElementById('doc-cost-breakdown').textContent = costLines.join('\n');
	}

	[elCity, elLocation, elModel, elGoal, elInstall, elDocs, elReserve].forEach(el => {
		el.addEventListener('input', updateBO);
		el.addEventListener('change', updateBO);
	});
	scopeRadios.forEach(r => r.addEventListener('change', updateBO));

	document.getElementById('bo-copy-btn').addEventListener('click', function() {
		const parts = [
			'TYTUŁ PROJEKTU:\n' + document.getElementById('doc-title').textContent,
			'SKRÓCONY OPIS PROJEKTU:\n' + document.getElementById('doc-short').textContent,
			'SZCZEGÓŁOWY OPIS I ZAKRES RZECZOWY:\n' + document.getElementById('doc-full').textContent,
			'UZASADNIENIE I OGÓLNODOSTĘPNOŚĆ:\n' + document.getElementById('doc-justification').textContent,
			'SZACUNKOWY KOSZTORYS (BRUTTO):\n' + document.getElementById('doc-cost-breakdown').textContent
		];
		navigator.clipboard.writeText(parts.join('\n\n====================\n\n')).then(() => {
			const btn = this;
			const orig = btn.textContent;
			btn.textContent = 'Skopiowano cały wniosek ✓';
			setTimeout(() => { btn.textContent = orig; }, 2400);
		});
	});

	updateBO();
})();
</script>

<?php
get_footer();
