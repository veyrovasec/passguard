import streamlit as st

from passguard import (
    calculate_score,
    check_breach,
    estimate_entropy,
    find_patterns,
    get_strength,
    get_tips,
)

from passphrase import (
    estimate_passphrase_entropy,
    generate_passphrase,
)


st.set_page_config(
    page_title="PassGuard",
    page_icon="🔐",
    layout="centered",
)


# ----------------------------
# Application styling
# ----------------------------

st.markdown(
    """
    <style>
    .block-container {
        max-width: 900px;
        padding-top: 3rem;
        padding-bottom: 3rem;
    }

    .hero {
        padding: 2rem;
        border: 1px solid rgba(128,128,128,0.25);
        border-radius: 18px;
        margin-bottom: 1.5rem;
        background: linear-gradient(
            135deg,
            rgba(55, 90, 140, 0.16),
            rgba(30, 160, 130, 0.08)
        );
    }

    .hero-label {
        font-size: 0.8rem;
        letter-spacing: 3px;
        font-weight: 700;
        opacity: 0.7;
    }

    .hero h1 {
        font-size: 3rem;
        margin: 0.5rem 0;
    }

    .hero p {
        opacity: 0.75;
        font-size: 1rem;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ----------------------------
# Shared assessment function
# ----------------------------

def display_results(password, passphrase_words=None):
    score = calculate_score(password)
    strength = get_strength(score)

    if passphrase_words is None:
        entropy = estimate_entropy(password)
        entropy_label = "Estimated character entropy"
    else:
        entropy = estimate_passphrase_entropy(passphrase_words)
        entropy_label = "Estimated word-selection entropy"

    patterns = find_patterns(password)
    tips = get_tips(password)

    st.subheader("Assessment results")

    col1, col2, col3 = st.columns(3)

    if passphrase_words is not None:
        st.info(
            "The character-variety score is a separate heuristic. "
            "For generated passphrases, word-selection entropy "
            "measures the randomness of the word choices."
        )

    st.caption(entropy_label)

    st.divider()

    st.subheader("Breach check")

    breach_count = check_breach(password)

    if breach_count is None:
        st.warning(
            "Breach check unavailable. "
            "The service could not be reached."
        )

    elif breach_count > 0:
        st.error(
            f"Found in known breaches: {breach_count:,} occurrences."
        )

    else:
        st.success(
            "No matching occurrence found in the HIBP data. "
            "This does not guarantee that the password is safe."
        )

    st.divider()

    st.subheader("Predictable patterns")

    if patterns:
        for pattern in patterns:
            st.warning(pattern)
    else:
        st.success("No predictable patterns detected.")

    if tips:
        with st.expander("Improvement suggestions"):
            for tip in tips:
                st.write(f"- {tip}")


# ----------------------------
# Application header
# ----------------------------

st.markdown(
    """
    <div class="hero">
        <div class="hero-label">VEYROVA SECURITY TOOLS</div>
        <h1>PassGuard 🔐</h1>
        <p>
            Understand password strength.
            Detect known breaches.
            Generate secure passphrases.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ----------------------------
# Main application sections
# ----------------------------

assessment_tab, generator_tab = st.tabs(
    ["Password assessment", "Passphrase generator"]
)


# ----------------------------
# Password assessment
# ----------------------------

with assessment_tab:
    st.header("Assess a password")

    st.write(
        "Evaluate password strength, predictable patterns, "
        "entropy, and known breach exposure."
    )

    with st.form("password_assessment", clear_on_submit=True):
        password_input = st.text_input(
            "Enter a sample password",
            type="password",
            help="Use a sample password, not a password from a real account.",
        )

        assess_clicked = st.form_submit_button(
            "Assess password",
            use_container_width=True,
        )

    if assess_clicked:
        if not password_input:
            st.warning("Please enter a sample password.")
        else:
            display_results(password_input)


# ----------------------------
# Passphrase generator
# ----------------------------

with generator_tab:
    st.header("Generate a passphrase")

    st.write(
        "Create a randomly selected sequence of words "
        "using Python's cryptographically secure secrets module."
    )

    word_count = st.slider(
        "Number of words",
        min_value=4,
        max_value=10,
        value=6,
    )

    separator = st.text_input(
        "Word separator",
        value="-",
        max_chars=5,
    )

    generate_clicked = st.button(
        "Generate and assess passphrase",
        use_container_width=True,
    )

    if generate_clicked:
        try:
            generated_phrase = generate_passphrase(
                word_count=word_count,
                separator=separator,
            )

            st.subheader("Your generated passphrase")

            st.code(generated_phrase, language=None)

            st.caption(
                "This phrase is displayed temporarily. "
                "PassGuard does not save it to a file or log."
            )

            st.divider()

            display_results(
                generated_phrase,
                passphrase_words=word_count,
            )

        except (ValueError, OSError) as error:
            st.error(f"Could not generate passphrase: {error}")


# ----------------------------
# Privacy information
# ----------------------------

st.divider()

with st.expander("How PassGuard protects your privacy"):
    st.write(
        """
        - Passwords are processed temporarily in application memory.
        - PassGuard does not write entered passwords or generated
          passphrases to files, databases, or application logs.
        - Passwords are hashed locally before a breach lookup.
        - Only the first five characters of the SHA-1 hash are
          sent to the Have I Been Pwned range API.
        - The remaining hash suffix is compared locally.
        - No password history is maintained.
        """
    )

    st.caption(
        "When hosted remotely, the server running PassGuard "
        "receives the submitted value for processing. "
        "Local execution keeps processing on your own computer."
    )

st.caption("PassGuard · Build. Test. Understand.")
