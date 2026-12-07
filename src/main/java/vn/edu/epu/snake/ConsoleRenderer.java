package vn.edu.epu.snake;

import java.util.List;

/** Ve bang thong tin va ban choi bang ky tu trong Console. */
public final class ConsoleRenderer {
    private ConsoleRenderer() { }

    public static void render(char[][] board, int score, int level, long tickMillis,
                              List<Integer> topScores) {
        clearScreen();
        System.out.println("SNAKE CONSOLE");
        System.out.printf("Diem: %d    Cap do: %d    Nhip: %d ms%n", score, level, tickMillis);
        System.out.println("Ky luc: " + formatScores(topScores));

        String border = "+" + "-".repeat(GameState.COLS) + "+";
        System.out.println(border);
        for (char[] row : board) {
            System.out.print('|');
            System.out.print(row);
            System.out.println('|');
        }
        System.out.println(border);
        System.out.println("Dieu khien tuc thoi: W/A/S/D hoac phim mui ten (khong can Enter) | Q de dung van");
        System.out.println("Moi 5 thuc an (50 diem) tang mot cap do.");
        System.out.flush();
    }

    private static String formatScores(List<Integer> topScores) {
        if (topScores.isEmpty()) return "chua co";
        StringBuilder result = new StringBuilder();
        for (int i = 0; i < topScores.size(); i++) {
            if (i > 0) result.append("  ");
            result.append(i + 1).append(") ").append(topScores.get(i));
        }
        return result.toString();
    }

    private static void clearScreen() {
        // Windows Terminal, PowerShell hien dai va terminal Unix xu ly ma ANSI.
        System.out.print("\u001B[H\u001B[2J");
    }
}
