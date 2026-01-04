# HAK5 WiFi Pager Theme Visual Renderer

An interactive web application that **visually renders** HAK5 WiFi Pager themes, showing exactly how they look on the device.

## Features

- 📱 **Pager Device Mockup** - 480x220 pixel display showing the actual theme
- 🎨 **Live Color Palette** - Visual swatches with RGB values for every color
- 🎛️ **UI Component Rendering** - See toggles, signals, buttons as they appear
- 📝 **Text Style Preview** - View different text sizes and colors
- 🖼️ **Asset Gallery** - Browse all theme images and graphics
- 🔄 **Interactive Theme Switcher** - Instantly compare different themes visually
- 🐭 **Live mouse cordinates** - See the location of the icons on the pager screen for better positioning.

## Screenshots

![Homescreen](./docs/homescreen.png) 

![Theme loaded](./docs/theme_loaded.png) 

![Bootscreen preview](./docs/boot_animation_preview.png) 

![Color palete preview](./docs/color_palete_preview.png) 

![Text style preview](./docs/text_style_previews.png) 

![Theme assets preview](./docs/theme_assets_preview.png)

![UI components preview](./docs/ui_components_previews.png) 

## Quick Start

### Option 1: Using Docker (Recommended)

Build and run with Docker Compose (easiest method):

```bash
docker-compose up
```

Or using Docker directly:

```bash
# Build the image
docker build -t hak5-theme-viewer .

# Run the container with your themes directory mounted
docker run -d -p 8000:8000 -v $(pwd)/themes:/app/themes:ro hak5-theme-viewer
```

Then open your browser to: http://localhost:8000

**Important**: The Docker container expects your themes to be in a `themes/` directory. The volume mount (`-v`) makes your local themes accessible to the container.

### Option 2: Using Python

```bash
python3 serve.py
```

This will:
- Start a local web server on port 8000
- Automatically open your default browser
- Display the theme viewer interface

### Option 3: Using Python's built-in server

```bash
python3 -m http.server 8000
```

Then open your browser to: http://localhost:8000/index.html

### Option 4: Using Node.js

If you have Node.js installed:

```bash
npx http-server -p 8000
```

Then open: http://localhost:8000/index.html

## Usage

1. **Select a Theme**: Click on any theme name in the left sidebar
2. **Click the home icon**: This loads the pager theme into the display window
2a. **Click on reload icon**: To reload all the asset files after changing positions of items.
3. **View the Visual Render**: See how the theme looks on the pager device
   - **Pager Display**: 480x220 mockup with actual backgrounds
   - **Color Palette**: All theme colors rendered as swatches
   - **Text Styles**: See how different text appears (size, color)
   - **UI Components**: View toggles, signals, and other controls
   - **Assets**: Browse all theme images
4. **Compare Themes**: Click different themes to see visual differences instantly

## What Gets Rendered

### Pager Device Display
- Actual 480x220 pixel display
- Background images from dashboard components
- Theme-specific colors and layouts

### Color Palette
- Every color defined in theme.json
- Visual swatch with RGB values
- Named colors (blue, red, green, etc.)

### UI Components
- **Toggles**: Enabled/disabled states with images
- **Signals**: WiFi/network signal indicators  
- **Text**: Different sizes (small, medium, large) and colors
- **Status Icons**: Battery, volume, brightness, etc.

### Assets
- All PNG files from the theme
- Status bar icons
- Button graphics
- Background images
- UI elements

## Theme Structure

Each theme directory contains:
- `theme.json` - Main configuration file with all theme settings
- `components/` - JSON files for UI components (menus, dialogs, templates, etc.)
- `assets/` - Image files (PNG, JPG, GIF) used by the theme

## Available Themes

The viewer automatically detects all themes in the `themes/` directory

## Requirements

- **Docker** (recommended) OR
- **Python 3.x** (for the serve.py script) OR
- **Node.js** (for http-server) OR
- Any static file web server
- Modern web browser (Chrome, Firefox, Safari, Edge)

## Technical Details

- Single-page application (SPA)
- No external dependencies
- Pure JavaScript (no frameworks required)
- Responsive design
- Automatic theme detection
- Dynamic content loading

## Docker Notes

The Docker setup provides a clean, isolated environment:
- **Port 8000**: The application runs on port 8000 inside the container and is mapped to port 8000 on your host
- **Volume Mount**: The `themes/` directory is mounted read-only into the container at `/app/themes`
- **Custom Themes**: To use your own themes, place them in the `themes/` directory before running the container

To stop the Docker container:
```bash
docker-compose down
```

To rebuild after making changes:
```bash
docker-compose up --build
```

## Troubleshooting

**Q: Theme not rendering?**
- Make sure you're running a web server (not opening index.html directly)
- If using Docker, verify the themes directory is properly mounted
- Check browser console for errors
- Verify theme.json exists in the theme directory

**Q: Images not displaying?**
- Ensure assets exist in `themes/[theme-name]/assets/`
- Check file paths in component JSON files
- Look for CORS errors in browser console

**Q: Colors look wrong?**
- Check theme.json color_palette section
- Verify RGB values are 0-255
- Some themes may use different color names

**Q: Pager display is blank?**
- Not all themes have dashboard backgrounds
- The display shows black by default (like the real device)
- Background images load from component JSON files
- Click the **Home button** on the pager display.

## Advanced: How It Works

The renderer reads theme.json and:
1. Loads the color palette
2. Finds component JSON files (dashboards, templates, etc.)
3. Extracts image paths and positions from components
4. Renders them in a 480x220 pager mockup
5. Displays UI elements with their actual graphics
6. Shows text with correct sizes and colors from templates

## License

This viewer is for helping to make HAK5 WiFi Pager themes.
