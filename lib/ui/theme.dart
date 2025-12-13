import 'package:flutter/material.dart';

/// Application theme and styling constants
class AppTheme {
  static const MaterialColor primarySwatch = Colors.blue;
  static const MaterialColor secondarySwatch = Colors.purple;

  static ThemeData get lightTheme {
    return ThemeData(
      primarySwatch: primarySwatch,
      colorScheme: ColorScheme.light(
        primary: primarySwatch,
        secondary: secondarySwatch,
        onPrimary: Colors.white,
        onSecondary: Colors.white,
        error: Colors.red,
        onError: Colors.white,
        surface: Colors.white,
        onSurface: Colors.black87,
      ),
      scaffoldBackgroundColor: Colors.grey[50],
      appBarTheme: AppBarTheme(
        elevation: 1,
          backgroundColor: Colors.white,
          iconTheme: IconThemeData(color: primarySwatch),
          titleTextStyle: const TextStyle(
          color: Colors.black87,
          fontSize: 20,
          fontWeight: FontWeight.w500,
        ),
      ),
        cardTheme: CardThemeData(
        elevation: 2,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(8),
        ),
      ),
      buttonTheme: ButtonThemeData(
        buttonColor: primarySwatch,
        textTheme: ButtonTextTheme.primary,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(4),
        ),
      ),
      elevatedButtonTheme: ElevatedButtonThemeData(
        style: ElevatedButton.styleFrom(
          elevation: 2,
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(4),
          ),
          padding: EdgeInsets.symmetric(horizontal: 16, vertical: 12),
        ),
      ),
      inputDecorationTheme: InputDecorationTheme(
        border: OutlineInputBorder(
          borderRadius: BorderRadius.circular(4),
        ),
        filled: true,
        fillColor: Colors.white,
        contentPadding: EdgeInsets.symmetric(horizontal: 12, vertical: 16),
      ),
      dividerTheme: DividerThemeData(
        space: 1,
        thickness: 1,
      ),
    );
  }

  static const double spacing = 8.0;
  static const double spacingXs = spacing / 2;
  static const double spacingSm = spacing;
  static const double spacingMd = spacing * 2;
  static const double spacingLg = spacing * 3;
  static const double spacingXl = spacing * 4;
  static const double spacingXxl = spacing * 6;

  static const double borderRadius = 4.0;
  static const double borderRadiusSm = borderRadius / 2;
  static const double borderRadiusLg = borderRadius * 2;

  static const Duration animationDurationShort = Duration(milliseconds: 200);
  static const Duration animationDurationMedium = Duration(milliseconds: 300);
  static const Duration animationDurationLong = Duration(milliseconds: 400);

  static const TextTheme textTheme = TextTheme(
    displayLarge: TextStyle(fontSize: 96.0, fontWeight: FontWeight.normal),
    displayMedium: TextStyle(fontSize: 60.0, fontWeight: FontWeight.normal),
    displaySmall: TextStyle(fontSize: 48.0, fontWeight: FontWeight.normal),
    headlineMedium: TextStyle(fontSize: 34.0, fontWeight: FontWeight.normal),
    headlineSmall: TextStyle(fontSize: 24.0, fontWeight: FontWeight.normal),
    titleLarge: TextStyle(fontSize: 20.0, fontWeight: FontWeight.w500),
    titleMedium: TextStyle(fontSize: 16.0, fontWeight: FontWeight.w500),
    titleSmall: TextStyle(fontSize: 14.0, fontWeight: FontWeight.w500),
    bodyLarge: TextStyle(fontSize: 16.0, fontWeight: FontWeight.normal),
    bodyMedium: TextStyle(fontSize: 14.0, fontWeight: FontWeight.normal),
    labelLarge: TextStyle(fontSize: 14.0, fontWeight: FontWeight.bold),
    bodySmall: TextStyle(fontSize: 12.0, fontWeight: FontWeight.normal),
    labelSmall: TextStyle(fontSize: 10.0, fontWeight: FontWeight.normal),
  );
}