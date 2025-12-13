"""
Theme definition for SARIMA application.
"""

# Color palette
COLORS = {
    'primary': {
        'main': '#1976d2',
        'light': '#2196f3',
        'dark': '#1565c0',
        'contrast': '#ffffff'
    },
    'secondary': {
        'main': '#f50057',
        'light': '#ff4081',
        'dark': '#c51162',
        'contrast': '#ffffff'
    },
    'error': {
        'main': '#dc2626',
        'light': '#ef4444',
        'dark': '#b91c1c',
        'contrast': '#ffffff'
    },
    'warning': {
        'main': '#ed6c02',
        'light': '#ff9800',
        'dark': '#e65100',
        'contrast': '#ffffff'
    },
    'info': {
        'main': '#0288d1',
        'light': '#03a9f4',
        'dark': '#01579b',
        'contrast': '#ffffff'
    },
    'success': {
        'main': '#16a34a',
        'light': '#22c55e',
        'dark': '#15803d',
        'contrast': '#ffffff'
    },
    'grey': {
        50: '#fafafa',
        100: '#f4f4f5',
        200: '#e4e4e7',
        300: '#d4d4d8',
        400: '#a1a1aa',
        500: '#71717a',
        600: '#52525b',
        700: '#3f3f46',
        800: '#27272a',
        900: '#18181b'
    },
    'background': {
        'default': '#f0f2f5',
        'paper': '#ffffff'
    },
    'text': {
        'primary': '#1f2937',
        'secondary': '#6b7280',
        'disabled': '#9ca3af'
    },
    'border': '#e5e7eb',
    'divider': '#e2e8f0'
}

# Typography
TYPOGRAPHY = {
    'h1': ('Segoe UI', 24, 'bold'),
    'h2': ('Segoe UI', 20, 'bold'),
    'h3': ('Segoe UI', 16, 'bold'),
    'h4': ('Segoe UI', 14, 'bold'),
    'h5': ('Segoe UI', 12, 'bold'),
    'body1': ('Segoe UI', 10),
    'body2': ('Segoe UI', 9),
    'button': ('Segoe UI', 10, 'bold'),
    'caption': ('Segoe UI', 8),
    'overline': ('Segoe UI', 7, 'bold')
}

# Spacing
SPACING = {
    'xs': 4,
    'sm': 8,
    'md': 16,
    'lg': 24,
    'xl': 32,
    'xxl': 48
}

# Shadows
SHADOWS = {
    'sm': {'color': '#00000020', 'offset': (0, 1), 'blur': 2},
    'md': {'color': '#00000030', 'offset': (0, 2), 'blur': 4},
    'lg': {'color': '#00000040', 'offset': (0, 4), 'blur': 8}
}

# Animation
TRANSITIONS = {
    'duration': {
        'shortest': 150,
        'shorter': 200,
        'short': 250,
        'standard': 300,
        'complex': 375,
        'enteringScreen': 225,
        'leavingScreen': 195
    },
    'easing': {
        'easeIn': 'cubic-bezier(0.4, 0, 1, 1)',
        'easeOut': 'cubic-bezier(0.0, 0, 0.2, 1)',
        'easeInOut': 'cubic-bezier(0.4, 0, 0.2, 1)'
    }
}

# Shape
SHAPE = {
    'borderRadius': {
        'none': 0,
        'sm': 4,
        'md': 8,
        'lg': 12,
        'xl': 16,
        'full': 9999
    }
}